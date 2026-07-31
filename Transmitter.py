from StreamReader import read_stream_file
from Modulator import Modulator
from TX_RRC import rrc_filter



class Transmitter:
    def __init__(self,sample_rate,modulation_type):
        self.sample_rate = sample_rate
        self.modulation_type = modulation_type

       

    def transmitter(self):

        # Input : Hex string stored in a text file
        # Output: bytes     
        data = read_stream_file("hex_stream.txt")

        # Input : bytes
        # Output: complex BPSK or QPSK symbols (I+jQ)
        mod = Modulator(data, self.modulation_type)
        iq = mod.modulate()

        # Input : complex BPSK or QPSK symbols (I+jQ)
        # Output: oversampled complex pulse-shaped IQ samples
        rrc_output = rrc_filter(iq)
        

        return {
        "iq":iq,
        "rrc_output":rrc_output, 
        }

