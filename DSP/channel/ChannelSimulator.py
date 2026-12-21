import math
import random
import numpy as np 

# FOR ALL THE METHODES INPUT AND OUTPUT IS ::
# Oversampled complex pulse-shaped IQ samples

# ChannelSimulator
# │
# ├── inject_doppler()---------- Done | doppler is fixed for now!
# ├── inject_awgn() ------------ Done
# ├── inject_isi()-------------- Done 
# ├── inject_carrier_offset()--- Done
# ├── inject_timing_offset()---- Done | using Linear Interpolation
# └── apply_channel(...)-------- Done


class Channel:
    def __init__(self, iq_samples):
        self.iq_samples = iq_samples


    #check
    def measure_frequency_offset(self, iq_samples, sample_rate):

        iq_samples = np.asarray(iq_samples, dtype=complex)

        phase_difference = np.angle(
            iq_samples[1:] * np.conj(iq_samples[:-1])
        )

        mean_phase = np.angle(
            np.mean(np.exp(1j * phase_difference))
        )

        measured = (
            mean_phase *
            sample_rate /
            (2 * np.pi)
        )

        return measured   


     

    def inject_doppler(self, sample_rate = 20000, doppler_hz=100):
        doppler_rotated_samples = []
        doppler_packet = []
        for n, sample in enumerate(self.iq_samples) :
            phase = (2*math.pi*doppler_hz) * n/sample_rate
            rotation = complex(math.cos(phase), math.sin(phase))
            new_sample = sample * rotation
            doppler_rotated_samples.append(new_sample) 

            doppler_packet.append({ # temporary | for trace purpose only
                "stage": "inject_doppler",
                "n":n,
                "phase":phase,
                "rotation":rotation,
                "new_sample":new_sample,
            })

        return { "doppler_rotated_samples":doppler_rotated_samples,
                "doppler_packet":doppler_packet}

    

    

    def inject_awgn(self,iq_samples,snr_db): # snr_db depened 
            
            inject_awgn_packet = []
            noisy_samples = []
    
            S_power = sum(abs(sample)**2 for sample in iq_samples) / len(iq_samples)
            snr_linear = 10 ** (snr_db / 10)
            noise_power = S_power / snr_linear
            sigma = math.sqrt(noise_power / 2)
            
            for n, sample in enumerate(iq_samples):
                noise_I = random.gauss(0, sigma)
                noise_Q = random.gauss(0, sigma)
                noise = complex(noise_I, noise_Q)
                new_sample = sample + noise
                noisy_samples.append(new_sample)
    
                inject_awgn_packet.append({ # temporary | for trace purpose only
                "stage": "inject_awgn",
                "n":n,
                "S_power": S_power,
                "snr_linear": snr_linear,
                "noise_power": noise_power,
                "sigma":sigma,
                "noise_I":noise_I,
                "noise_Q":noise_Q,
                "new_sample":new_sample,
            })  
                 
            return {
            "noisy_samples": noisy_samples,
            "inject_awgn_packet": inject_awgn_packet
            }

    def inject_isi(self, iq_samples, taps=None):

            #Channel Coefficients represent Channel Impulse Response
            if taps is None:
                taps = [1.0, 0.5, 0.2] #this tap make changes but not too strong to affect the bit decision
                #taps = [1.0, -1.5, 1.0]

            #Convolution , mode same so it won't increment samples number
            received = np.convolve(iq_samples, taps, mode="same")
    
            isi_packet = []
    
            for n, sample in enumerate(received):
                isi_packet.append({
                    "stage": "inject_isi",
                    "n": n,
                    "sample": sample,
                })
    
            return {
                "received": received,
                "isi_packet": isi_packet,
            }



    def inject_carrier_offset(self, iq_samples, sample_rate, carrier_offset=25):

        n = np.arange(len(iq_samples))

        phase = 2 * np.pi * carrier_offset * n / sample_rate

        carrier_offset_signal = iq_samples * np.exp(1j * phase)


        return {
                    "carrier_offset_signal": carrier_offset_signal
                }




    def inject_timing_offset(self, iq_samples, offset=0.3):
        time_offset_samples = []
        
        for i in range(len(iq_samples)):

            #prepare variables
            position =  i - offset
            integer = math.floor(position)
            fraction = position - integer

            # to  handle boundary
            if integer < 0: # handle the beginning
                current = 0j
                next_sample = iq_samples[0]

            elif integer + 1 >= len(iq_samples): # handle the end
                current = iq_samples[-1]
                next_sample = 0j

            else: # the samples
                current = iq_samples[integer]
                next_sample = iq_samples[integer + 1]

            # linear interpolation
            # new_sample = (1-d)*sample[i] + d*sample[i+1]
            new = (1-fraction)*current + fraction*next_sample
            time_offset_samples.append(new)
                        
        return {
        "time_offset_samples": time_offset_samples
        }

  

    def apply_channel(self, sample_rate=20000, doppler_hz=100, snr_db=20, carrier_offset=25):

        # Step 1 : Inject Doppler
        doppler_result = self.inject_doppler(
            sample_rate=sample_rate,
            doppler_hz=doppler_hz,
        )

        doppler_samples = doppler_result["doppler_rotated_samples"]


        # Step 2 : Inject AWGN
        awgn_result = self.inject_awgn(
            doppler_samples,
            snr_db=snr_db,
        )

        noisy_samples = awgn_result["noisy_samples"]


        # Step 3 Inject ISI
        isi_result = self.inject_isi(doppler_samples
            # noisy_samples
        )

        isi_samples = isi_result["received"]


        # Step 4 : Inject Carrier Offset
        carrier_offset_result = self.inject_carrier_offset(
            # isi_samples,
            isi_samples,
            sample_rate=sample_rate,
            carrier_offset=carrier_offset
        )

        carrier_offset_signal = carrier_offset_result["carrier_offset_signal"]


        # Step 5 : Inject Timing Offset
        timing_offset_result = self.inject_timing_offset(
            carrier_offset_signal
        )
    
        time_offset_sample = timing_offset_result["time_offset_samples"]



        # print("After Doppler:", self.measure_frequency_offset(
        #     doppler_samples,
        #     sample_rate
        # ))

        # print("After AWGN:", self.measure_frequency_offset(
        #     noisy_samples,
        #     sample_rate
        # ))

        # print("After ISI:", self.measure_frequency_offset(
        #     isi_samples,
        #     sample_rate
        # ))

        # print("After Carrier Offset:", self.measure_frequency_offset(
        #     carrier_offset_signal,
        #     sample_rate
        # ))


        return {  
        "doppler_rotated_samples": doppler_samples,
        # "noisy_samples": noisy_samples,
        "isi_samples": isi_samples,
        "carrier_offset_signal": carrier_offset_signal,
        "time_offset_samples": time_offset_sample,
        

        #trace        
        "doppler_packet": doppler_result["doppler_packet"],
        # "inject_awgn_packet": awgn_result["inject_awgn_packet"],
        "isi_packet": isi_result["isi_packet"],
        "time_offset_samples": timing_offset_result["time_offset_samples"],
        }



