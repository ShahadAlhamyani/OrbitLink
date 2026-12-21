from transmitter.GMSK_Modulator import gmsk_modulator


class Modulator:
    def __init__(self,bits, modulation_type="QPSK"):   
        self.bits = bits
        self.modulation_type = modulation_type


       
    def modulate(self):

        if self.modulation_type == "BPSK":
            return self.BPSK_modulate()
        
        elif self.modulation_type == "QPSK":
            return self.QPSK_modulate()
        
        elif self.modulation_type == "GMSK":
           return gmsk_modulator(self.bits)

        else:
            raise ValueError(f"Unsupported modulation: {self.modulation_type}")


          
    def BPSK_modulate(self):
        iq_samples = []

        for byte in self.bits:
            for bit in range(8):
                b = (byte >> (7 - bit)) & 1

                if b == 1:
                    iq_samples.append(complex(1, 0))
                else:
                    iq_samples.append(complex(-1, 0))

        return iq_samples



    def QPSK_modulate(self):
        iq_samples = []

        for byte in self.bits:
            for bit in range(0,8,2):

                b1 = (byte >> (7-bit)) & 1
                b2 = (byte >> (6-bit)) & 1

                #Gray mapping
                if b1 == 0 and b2 == 0:
                    iq_samples.append(complex(1,1))

                elif b1 == 0 and b2 == 1:
                    iq_samples.append(complex(-1,1))

                elif b1 == 1 and b2 == 1:    
                    iq_samples.append(complex(-1,-1))

                else: #b1 == 1   b2 == 0
                    iq_samples.append(complex(1,-1))  
   
        return iq_samples            

