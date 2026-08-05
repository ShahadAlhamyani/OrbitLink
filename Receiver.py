import numpy as np

from Doppler_Correction import doppler_correction
from RX_RRC import rrc_filter
from Clock_Recovery import clock_recovery
from Carrier_Recovery import carrier_recovery
from Adaptive_Equalizer import AdaptiveEqualizer
from Demodulator import Demodulator
from phase_recovery import phase_recovery
from GMSK_Deodulator import gmsk_demodulator


class Receiver:

    def __init__(self, sample_rate, demodulation_type):
        self.sample_rate = sample_rate
        self.demodulation_type = demodulation_type

    def receiver(self, data):


        # ==================================================
        # 1. Carrier Recovery
        # Input  : Doppler-corrected complex IQ samples
        # Output : Carrier-corrected complex IQ samples
        # ==================================================
        
        after_carrier_recovery = carrier_recovery(
            data,
            self.sample_rate,
            # 4,
            self.demodulation_type
        )

        # ==================================================
        # 2. Doppler Correction
        # Input  : received complex IQ samples
        # Output : Doppler-corrected complex IQ samples
        # ==================================================

        # after_dop_cor = doppler_correction(
        #     self.sample_rate,
        #     after_carrier_recovery,
        #     100
        # )


        # ==================================================
        # BPSK / QPSK
        # ==================================================

        if self.demodulation_type in ("BPSK", "QPSK"):

            # ==================================================
            # 3. RX RRC
            # Input  : Carrier-corrected IQ samples
            # Output : Matched-filtered IQ samples
            # ==================================================

            rx_rrc = rrc_filter(after_carrier_recovery
                # after_dop_cor
            )

            # RRC filter delay
            recovered_symbols = rx_rrc[32::4]


        #     # --------------------------------
        #     # 4. Phase Recovery | No need, it was a try to fix "Inject Carrier Offset" 
        #     # --------------------------------

        #     known_preamble_symbols = np.array([
        #         1, -1, 1, -1,
        #         1, -1, 1, -1,
        #         1, -1, 1, -1,
        #         1, -1, 1, -1,
        #         1, -1, 1, -1,
        #         1, -1, 1, -1,
        #         1, -1, 1, -1,
        #         1, -1, 1, -1
        #     ])

        #     after_phase_recovery = phase_recovery(
        #         recovered_symbols,
        #         known_preamble_symbols
        # )



            # # ==================================================
            # # 4. Desired / Reference Symbols
            # # ==================================================

            # original_data = bytes.fromhex(
            #     "AA AA AA AA 0C 1A C0 2F 00 07"
            # )

            # original_bits = []

            # for byte in original_data:
            #     for bit in f"{byte:08b}":
            #         original_bits.append(int(bit))

            # desired_symbols = np.array(
            #     [
            #         1 if bit == 1 else -1
            #         for bit in original_bits
            #     ],
            #     dtype=complex
            # )


            # # ==================================================
            # # 5. Adaptive Equalizer
            # # Input  : ISI-distorted symbols
            # # Output : Equalized symbols
            # # ==================================================

            # print("First 20 received symbols:")

            # for i, s in enumerate(recovered_symbols[:20]):
            #     print(i, s)

            # print("\nFirst 20 desired symbols:")

            # for i, s in enumerate(desired_symbols[:20]):
            #     print(i, s)



            # equalized_symbols, weights = AdaptiveEqualizer(
            #     recovered_symbols,
            #     desired_symbols
            # )



            # print("Final weights:", weights)
            # print("Equalized length:", len(equalized_symbols))

            # print("First 20 equalized symbols:")
            # for i, s in enumerate(equalized_symbols[:20]):
            #     print(i, s)



        #     # ==================================================
        #     # 4. Clock Recovery
        #     # Input  : 4 samples/symbol
        #     # Output : 1 symbol/sample
        #     # ==================================================

        #     recovered_symbols = clock_recovery(
        #         rx_rrc,
        #         4
        #     )


            # ==================================================
            # 6. Demodulation
            # Input  : recovered symbols
            # Output : bits
            # ==================================================

            demod = Demodulator(
                recovered_symbols,
                self.demodulation_type
            )

            bits = demod.demodulate()

        # else:
        #     equalized_symbols = None
        #     weights = None
        #     bits = []
        # # ==================================================
        # # GMSK
        # # ==================================================

        # elif self.demodulation_type == "GMSK":

        #     rx_rrc = None

        #     recovered_symbols = None

        #     bits = gmsk_demodulator(
        #         after_carrier_recovery
        #     )


        return {
            # "doppler_correction": after_dop_cor,
            # "carrier_recovery": after_carrier_recovery,
            "rrc_output": rx_rrc,
            # "recovered_symbols": recovered_symbols,
            # "equalized_symbols": equalized_symbols,
            # "equalizer_weights": weights,
            "bits": bits,
        }