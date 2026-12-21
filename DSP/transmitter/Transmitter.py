from pathlib import Path

DSP_ROOT = Path(__file__).resolve().parents[1]

from utilities.StreamReader import read_stream_file
from transmitter.Modulator import Modulator
from transmitter.TX_RRC import rrc_filter



class Transmitter:
    def __init__(self,sample_rate,modulation_type):
        self.sample_rate = sample_rate
        self.modulation_type = modulation_type

       

    def transmitter(self):



        # Input : Hex string stored in a text file
        # Output: bytes     
        data = read_stream_file(str(DSP_ROOT / "data" / "hex_stream.txt"))
        

        # Input : bytes
        # Output: complex BPSK or QPSK symbols (I+jQ)
        mod = Modulator(data, self.modulation_type)
        iq = mod.modulate()


        if self.modulation_type in ("BPSK", "QPSK"):

            # Input : complex BPSK or QPSK symbols (I+jQ)
            # Output: oversampled complex pulse-shaped IQ samples
            rrc_output = rrc_filter(iq)
            output = rrc_output

        elif self.modulation_type == "GMSK":

            # GMSK already performs its Gaussian filtering
            # and frequency/phase modulation internally
            output = iq    

        
        else:
            raise ValueError(
                f"Unsupported modulation type: {self.modulation_type}"
            )    


        return {
        "data":data,    
        "iq":iq,
        "output":output, 
        }

