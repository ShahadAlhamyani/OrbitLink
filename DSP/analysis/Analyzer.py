from pathlib import Path

DSP_ROOT = Path(__file__).resolve().parents[1]

import numpy as np
import matplotlib
matplotlib.use("TkAgg")
import matplotlib.pyplot as plt

# print(matplotlib.get_backend())

class IQanalyzer:
    def __init__(self, sample_rate):
        self.sample_rate = sample_rate


# it was fft_size=64, overlap=32 for BPSK AND QPSK
    def compute_waterfall(self, iq_samples, fft_size=8, overlap=4):
        num_samples = len(iq_samples)
        step = fft_size - overlap
        
        num_segments = (num_samples - fft_size)  // step + 1
        
        if num_segments <= 0:
            raise ValueError(
                f"Not enough IQ samples for FFT. "
                f"Need at least {fft_size}, got {len(iq_samples)}."
            )
            
        waterfall_matrix = []

        # freq = np.fft.fftshift(
        # np.fft.fftfreq(fft_size, d=1/self.sample_rate)
        # )
        
        #each 512 represent one segment
        for i in range(num_segments):
            start_idx = i * step
            end_idx = start_idx + fft_size
            
           
            window_samples = iq_samples[start_idx:end_idx]
            
            windowed_samples = window_samples * np.hanning(fft_size)

                    
            #Time Domain to Frequency Domain
            fft_result = np.fft.fft(windowed_samples)
            
            fft_shifted = np.fft.fftshift(fft_result)
            
            # Power Spectral Density - PSD (Magnitude) 
            psd = np.abs(fft_shifted) ** 2
            #(dB) 
            psd_db = 10 * np.log10(psd + 1e-10)
            
            waterfall_matrix.append(psd_db)
            
        return np.array(waterfall_matrix)

    def display_waterfalls(self, waterfalls):

        plt.figure(figsize=(12, 8))

        for i, (name, matrix) in enumerate(waterfalls.items()):
            plt.subplot(3, 3, i + 1)
            plt.imshow(
            matrix,
            aspect="auto",
            origin="lower",
            cmap="viridis"
            )

            plt.title(f"Waterfall - {name}")
            plt.xlabel("Frequency Bin")
            plt.ylabel("Time Segment")
            plt.colorbar(label="Power (dB)")
            plt.tight_layout()
        plt.savefig(str(DSP_ROOT / "outputs" / "Waterfall.png"))  
        plt.show()




    def display_eye_diagram(self, iq_samples, samples_per_symbol=4, symbols_per_trace=2):

        trace_length = samples_per_symbol * symbols_per_trace

        plt.figure(figsize=(12, 8))

        for i, (name, samples) in enumerate(iq_samples.items()):

            samples = np.asarray(samples)

            plt.subplot(3, 3, i + 1)

            for start in range(0, len(samples) - trace_length, samples_per_symbol):

                segment = samples[start:start + trace_length]

                plt.plot(segment.real, color="blue", alpha=0.3)

            plt.title(f"Eye Diagram - {name}")
            plt.xlabel("Symbol Time")
            plt.ylabel("Amplitude")
            plt.grid(True)

        plt.tight_layout()
        plt.savefig(str(DSP_ROOT / "outputs" / "Eye_Diagram.png"))
        plt.show()



    def display_spectrum(self, signals):

        plt.figure(figsize=(12, 8))

        for i, (name, iq_samples) in enumerate(signals.items()):

            iq_samples = np.asarray(iq_samples)

            spectrum = np.fft.fftshift(np.fft.fft(iq_samples))
            spectrum_db = 20 * np.log10(np.abs(spectrum) + 1e-12)

            frequency = np.fft.fftshift(
                np.fft.fftfreq(len(iq_samples), d=1/self.sample_rate)
            )

            plt.subplot(3, 3, i + 1)
            plt.plot(frequency, spectrum_db)

            plt.title(name)
            plt.xlabel("Frequency (Hz)")
            plt.ylabel("Magnitude (dB)")
            plt.grid(True)

        plt.tight_layout()
        plt.savefig(str(DSP_ROOT / "outputs" / "Spectrum.png"))
        plt.show()    


    def display_constellation(self, signals):

        plt.figure(figsize=(12, 8))

        for i, (name, iq_samples) in enumerate(signals.items()):

            iq_samples = np.asarray(iq_samples)

            plt.subplot(3, 3, i + 1)

            plt.scatter(
                iq_samples.real,
                iq_samples.imag,
                s=8,
                alpha=0.5
            )

            plt.title(name)
            plt.xlabel("In-phase (I)")
            plt.ylabel("Quadrature (Q)")
            plt.grid(True)
            plt.axis("equal")

        plt.tight_layout()
        plt.savefig(str(DSP_ROOT / "outputs" / "Constellation.png"))
        plt.show()