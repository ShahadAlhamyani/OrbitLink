import numpy as np

from synchronization.Doppler_Correction import doppler_correction
from receiver.RX_RRC import rrc_filter
from synchronization.Clock_Recovery import clock_recovery
from synchronization.Carrier_Recovery import carrier_recovery
from equalization.Adaptive_Equalizer import AdaptiveEqualizer
from receiver.Demodulator import Demodulator
from synchronization.phase_recovery import phase_recovery
from receiver.GMSK_Deodulator import gmsk_demodulator


class Receiver:

    def __init__(self, sample_rate, demodulation_type):
        self.sample_rate = sample_rate
        self.demodulation_type = demodulation_type


    def receiver(self, data):

        # ==================================================
        # 1. Carrier Recovery
        # ==================================================

        after_carrier_recovery = carrier_recovery(
            data,
            self.sample_rate,
            self.demodulation_type
        )

        # print("\n========== CARRIER RECOVERY OUTPUT ==========")

        # for i in range(220, min(330, len(after_carrier_recovery))):
        #     print(
        #         f"{i:03d}: "
        #         f"{after_carrier_recovery[i].real:+.6f}"
        #     )

        # ==================================================
        # 2. BPSK / QPSK
        # ==================================================

        if self.demodulation_type in ("BPSK", "QPSK"):

            # ==================================================
            # 3. RX RRC
            # ==================================================

            rx_rrc = rrc_filter(
                after_carrier_recovery
            )

            # RRC filter delay
            filtered_signal = rx_rrc [32:]
            # filtered_signal = rx_rrc[32::4]
            

            # ==================================================
            # 4. Clock Recovery
            # ==================================================

            print("Input to Clock Recovery :", len(filtered_signal))


            recovered_symbols, gardner_debug = clock_recovery(
                filtered_signal,
                4
            )

            recovered_symbols = np.asarray(
                recovered_symbols
            )

            print("Output from Clock Recovery:", len(recovered_symbols))

            # ==================================================
            # 5. Demodulation
            # ==================================================

            demod = Demodulator(#filtered_signal,
                recovered_symbols,
                self.demodulation_type
            )

            bits = demod.demodulate()

        return {
            "carrier_recovery": after_carrier_recovery,
            "rrc_output": rx_rrc,
            "filtered_signal": filtered_signal,
            "recovered_symbols": recovered_symbols,
            "bits": bits,
        }