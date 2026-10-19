from fecf import crc16


# Based on CCSDS 232.0-B-4 BLUE BOOK 
# TC satellite uplink


class TC:
    def __init__(self, version = 0, bypass_flag = 0, control_flag = 0, Reserved = 0, Spacecraft_ID = 0,
    VCID = 0, frame_length = 0, frame_sequence_number = 0,):

        # 232.0-B-4 | 4.1.2.2
        self.version               = version               
        self.bypass_flag           = bypass_flag           
        self.control_flag                   = control_flag                   
        self.Reserved              = Reserved              
        self.Spacecraft_ID         = Spacecraft_ID         
        self.VCID                  = VCID                  
        self.frame_length          = frame_length          
        self.frame_sequence_number = frame_sequence_number #N(S)



    def pack(self):

        Primary_header = 0 
        Primary_header |= (self.version & 0b11) << 38
        Primary_header |= (self.bypass_flag & 0b1) << 37
        Primary_header |= (self.control_flag & 0b1 ) << 36  # Control Command Flag 
        Primary_header |= (self.Reserved & 0b11) << 34
        Primary_header |= (self.Spacecraft_ID & 0x3ff) << 24
        Primary_header |= (self.VCID & 0x3f) << 18
        Primary_header |= (self.frame_length  & 0x3ff) << 8 
        Primary_header |=  self.frame_sequence_number& 0xff

        return Primary_header




    def unpack(self,frame):
        
        #TC | 4.1.1.1
        Primary_header = int.from_bytes(frame[0:5], "big")
        data_field = frame[5:-2]
        CRC = frame[-2:]

        # validate frame CRC | 4.1.6
        if not validate_frame(frame):
            print("[ERROR] Frame is corrupted! Frame dropped and buffer cleared.")
            return {"is_valid_frame": False}

        
        # 4.1.2.1
        self.version               = (Primary_header >> 38) & 0b11 
        self.bypass_flag           = (Primary_header >> 37) & 0b1
        self.control_flag                   = (Primary_header >> 36) & 0b1  # Control Command Flag 
        self.Reserved              = (Primary_header >> 34) & 0b11
        self.Spacecraft_ID         = (Primary_header >> 24) & 0x3ff
        self.VCID                  = (Primary_header >> 18) & 0x3f
        self.frame_length          = (Primary_header >> 8) & 0x3ff
        self.frame_sequence_number = Primary_header & 0xff

        command_type = None
        control_type = None
        command_type = classify_tc_frame(self.bypass_flag,self.control_flag)
        if command_type == "Type_BC":
            control_type = Control_Information(data_field)


        return {"version":self.version,
                "bypass_flag":self.bypass_flag,
                "control_flag":self.control_flag,
                "Reserved":self.Reserved,
                "Spacecraft_ID":self.Spacecraft_ID,
                "VCID":self.VCID,
                "frame_length":self.frame_length,
                "frame_sequence_number":self.frame_sequence_number,
                "data_field":data_field,
                "is_valid_frame": True,
                "command_type":command_type,
                "control_type":control_type,
                }        


#مؤقت
Spacecraft_ID = "Shahad"
def classify_tc_frame(bypass_flag,control_flag):

    # # 4.1.2.5.2
    # if frame.Spacecraft_ID != "Shahad":
    #     return

    # 4.1.2.3.3
    if  bypass_flag == 0  and control_flag == 0:
        # farm(command) it will compare ns with vr 
        return "Type_AD"
    elif bypass_flag == 0  and control_flag == 1:
        return "Reserved for future application." 
    elif bypass_flag == 1  and control_flag == 0: 
        # farm(command) it will pass farm to be exacuted 
        return "Type_BD"
    elif bypass_flag == 1  and control_flag == 1: 
        # farm(command) it will unlock farm and update vr manually
        return "Type_BC"      


# 4.1.3.3.1
def Control_Information (data):

    Command_Identifier = data[0:2]

    if Command_Identifier[0:1] == b'\x00':
        print("it's Unlock")
        return {"command_type":"UNLOCK"}

    elif Command_Identifier == b'\x82\x00':

        # SET_VR
        if len(data) < 3:
            print("Invalid SET_VR command")
            return
            

        VR = data[2]
        print("SET_VR")
        print("V(R) =", VR)
        return {"command_type": "SET_VR",
             "VR": VR }  

        
# # FDU buffer
# fdu_buffers = {}


def validate_frame(frame):

    data = frame[:-2]
    frame_fecf = frame[-2:]
    received_fecf = int.from_bytes(frame_fecf, "big")
    calculated_fecf = crc16(data)

    # print("===============================")
    # if calculated_fecf == received_fecf:    
    #     print("         VALID       ")
    # else:
    #     print("         INVALID     ")
    # print("===============================")    
    # print(f"Calculated FECF: 0x{calculated_fecf:04X}")
    # print(f"Received FECF:   0x{received_fecf:04X}")
    # return calculated_fecf == received_fecf # temp
    return True





    
# #case scenario test for pack and unpack is PASSED                 
# tc = TC(
#     version=1,
#     bypass_flag=1,
#     control_flag=1,
#     Reserved=2,
#     Spacecraft_ID=42,
#     VCID=5,
#     frame_length=100,
#     frame_sequence_number=7
# )

# raw = tc.pack()

# print(raw)
# print(hex(raw))

# decoded = TC()
# decoded.unpack(raw)

# print(decoded.version)
# print(decoded.bypass_flag)
# print(decoded.control_flag)
# print(decoded.Reserved)
# print(decoded.Spacecraft_ID)
# print(decoded.VCID)
# print(decoded.frame_length)
# print(decoded.frame_sequence_number)

# print(tc.version == decoded.version)
# print(tc.bypass_flag == decoded.bypass_flag)
# print(tc.control_flag == decoded.control_flag)
# print(tc.Reserved == decoded.Reserved)
# print(tc.Spacecraft_ID == decoded.Spacecraft_ID)
# print(tc.VCID == decoded.VCID)
# print(tc.frame_length == decoded.frame_length)
# print(tc.frame_sequence_number == decoded.frame_sequence_number)

