from iq_analyzer import iq_analyzer
from Doppler_Correction import doppler_correction
from RX_RRC import rrc_filter
from Clock_Recovery import clock_recovery
from Adaptive_Equalizer import AdaptiveEqualizer
from Carrier_Recovery import carrier_recovery
from Demodulator import Demodulator


class Receiver:
    def __init__(self,sample_rate,demodulation_type):
        self.sample_rate = sample_rate
        self.demodulation_type = demodulation_type


    def receiver(self,data):

        # Input : pulse-shaped complex IQ samples
        # Output: Doppler-corrected complex IQ samples
        after_dop_cor = doppler_correction(self.sample_rate,data,100)

        # Input : Doppler-corrected complex IQ samples
        # Output: Carrier-corrected complex IQ samples
        after_carrier_recovery = carrier_recovery(after_dop_cor)

        # Input : Carrier-corrected complex IQ samples
        # Output: matched-filtered complex IQ samples
        rx_rrc = rrc_filter(after_carrier_recovery)

        # Input : matched-filtered complex IQ samples
        # Output: recovered complex symbols
        recovered_symbols = clock_recovery(rx_rrc,4)

        # Input : recovered complex symbols
        # Output: equalized complex symbols
        equalized_symbols = AdaptiveEqualizer(recovered_symbols,)

        # Input : equalized complex BPSK symbols
        # Output: bits
        demod = Demodulator(equalized_symbols,self.demodulation_type)
        demod_iq = demod.demodulate()




        #print
        print("\n========== RECEIVER LENGTHS ==========")

        print("Input IQ              :", len(data))
        print("After Doppler         :", len(after_dop_cor))
        print("After Carrier Recovery:", len(after_carrier_recovery))

        if self.demodulation_type in ("BPSK", "QPSK"):
            print("After RRC             :", len(rx_rrc))
            print("Recovered Symbols     :", len(recovered_symbols))

        print("Equalized Symbols     :", len(equalized_symbols))
        print("Recovered Bits        :", len(demod_iq))



        return {
        "doppler_correction": after_dop_cor,
        "carrier_recovery":after_carrier_recovery,
        "rrc_output": rx_rrc,
        "recovered_symbols": recovered_symbols,
        "equalized_symbols": equalized_symbols,
        "bits": demod_iq,
        }    