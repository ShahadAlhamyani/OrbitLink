
class Demodulator:
    def __init__(self, iq_sample, demodulation_type="QPSK", extracted_bits=None):

        self.iq_sample = iq_sample
        self.demodulation_type = demodulation_type
        self.extracted_bits = extracted_bits if extracted_bits is not None else []




    def demodulate(self):
        self.extracted_bits = []
        
        if self.demodulation_type == "BPSK":
            return self.BPSK_demodulate()
        
        elif self.demodulation_type == "QPSK":
            return self.QPSK_demodulate()   
        
        else:
            raise ValueError(f"Unsupported Demodulation: {self.demodulation_type}")
  

            
    def BPSK_demodulate(self):

        for sample in self.iq_sample:

            I = sample.real
            Q = sample.imag

            if I >= 0:
                self.extracted_bits.append("1")

            elif I < 0:
                self.extracted_bits.append("0")

        return self.extracted_bits 

     
    def QPSK_demodulate(self):
        
        for sample in self.iq_sample :
            I = sample.real  # horizontal axis
            Q = sample.imag  # vertical axis 

            #Gray mapping
            if I > 0 and Q > 0 :    #1,1
                self.extracted_bits.append ("00")
            elif I < 0 and Q > 0 :  #-1,1
                self.extracted_bits.append ("01")
            elif I < 0 and Q < 0 :  #-1,-1
                self.extracted_bits.append ("11")
            elif I > 0 and Q < 0 :  #1,-1
                self.extracted_bits.append ("10")

        return self.extracted_bits        
