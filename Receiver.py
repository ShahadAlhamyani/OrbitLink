from iq_analyzer import iq_analyzer
from Doppler_Correction import doppler_correction
from RX_RRC import rrc_filter
from Clock_Recovery import clock_recovery
from Adaptive_Equalizer import AdaptiveEqualizer
from Carrier_Recovery import carrier_recovery
from Demodulator import Demodulator
from GMSK_Deodulator import gmsk_demodulator


class Receiver:

    def __init__(self, sample_rate, demodulation_type):
        self.sample_rate = sample_rate
        self.demodulation_type = demodulation_type


    def receiver(self, data):

        # Input : received complex IQ samples
        # Output: Doppler-corrected complex IQ samples
        after_dop_cor = doppler_correction(
            self.sample_rate,
            data,
            100
        )

        # Input : Doppler-corrected complex IQ samples
        # Output: Carrier-corrected complex IQ samples
        after_carrier_recovery = carrier_recovery(
            after_dop_cor
        )


        if self.demodulation_type in ("BPSK", "QPSK"):

            # Input : Carrier-corrected complex IQ samples
            # Output: matched-filtered complex IQ samples
            rx_rrc = rrc_filter(
                after_carrier_recovery
            )

            output = rx_rrc

            # Input : matched-filtered complex IQ samples
            # Output: recovered complex symbols
            recovered_symbols = clock_recovery(
                output,
                4
            )


        elif self.demodulation_type == "GMSK":

            # GMSK does not use RRC
            # Input : Carrier-corrected complex IQ samples
            # Output: complex GMSK IQ samples
            rx_rrc = None

            output = after_carrier_recovery

            # GMSK demodulator performs symbol timing internally
            recovered_symbols = output


        # Input : recovered complex symbols
        # Output: equalized complex symbols
        equalized_symbols = AdaptiveEqualizer(
            recovered_symbols
        )


        if self.demodulation_type in ("BPSK", "QPSK"):

            # Input : equalized complex BPSK/QPSK symbols
            # Output: bits
            demod = Demodulator(
                equalized_symbols,
                self.demodulation_type
            )

            bits = demod.demodulate()


        elif self.demodulation_type == "GMSK":

            # Input : equalized complex GMSK IQ samples
            # Output: bits
            bits = gmsk_demodulator(
                equalized_symbols
            )


        return {
            "doppler_correction": after_dop_cor,
            "carrier_recovery": after_carrier_recovery,
            "rrc_output": rx_rrc,
            "recovered_symbols": recovered_symbols,
            "equalized_symbols": equalized_symbols,
            "bits": bits,
        }