#Frame Operation Procedure-1

class FOP:

    def __init__(
        self,version = 0,bypass_falg = 0, CCF=0, Reserved = 0, SpacecraftID = 0,
        VCID=0, Frame_length = 0, Frame_Sequence__Number = 0, data_payload = 0
    ):
        
        self.version                 = version               
        self.bypass_falg             = bypass_falg         
        self.CCF                     = CCF                 
        self.Reserved                = Reserved            
        self.SpacecraftID            = SpacecraftID          
        self.VCID                    = VCID                  
        self.Frame_length            = Frame_length          
        self.Frame_Sequence__Number  = Frame_Sequence__Number
        self.data_payload            = data_payload          


    def FOP_state(self):
        next_send_sequence_number=0
        expected_reprot_value=0
        fop_state="defult"
        buffer=0
        timer=0
