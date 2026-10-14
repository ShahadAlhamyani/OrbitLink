from tc_frame import TC
from FARM1 import FARM1
from CLCW import CLCW


class Satellite:
    def __init__(self, name="CubeSat"):
        self.name = name
        self.frame = TC()
        
        self.farm = FARM1()
        self.clcw = CLCW(
                control_type=0,
                clcw_version=0,
                status_field=0,
                cop=1,
                VCID=0,
                reserved=0,
                No_RF_Available=0,
                No_Bit_Lock=0,
                Reserved_2=0
            )    


    def receive_tc(self, frame=None, is_buffer_available=True,
        is_valid_frame=True, is_buffer_release=False,
        is_clcw_time=False):
        
        flags = None

        if frame is not None:
            frame_data = self.frame.unpack(frame)
            
            if frame_data["is_valid_frame"] is True:
                flags = {"control_flag": frame_data["control_flag"],
                        "bypass_flag":frame_data["bypass_flag"],
                        "frame_sequence_number":frame_data["frame_sequence_number"]}
            
        elif is_buffer_release == True or is_clcw_time == True:
            pass
        
        
        
        else:
            print("[WARNING] NO FARME!") 
            return None   

        # Satellite → TC.unpack() → FARM1.process_frame()
        farm_result = self.farm.process_frame(tc_frame=flags,is_buffer_available=is_buffer_available,
            is_valid_frame = frame_data["is_valid_frame"],
            is_buffer_release=is_buffer_release,
            is_clcw_time=is_clcw_time)
            
    

        if farm_result is None:
            print("[WARNING] NO FARM EVENT!")
            return None

        # 1. Handle CLCW Event
        if farm_result["Event"] == "E11":
            return self.generate_clcw()

        # 2. Check FARM Acceptance
        ac = farm_result["action_result"]

        if ac is None or ac["accepted"] == False:
            return None

        # 3. Frame Accepted
        if ac["accepted"] == True:
            # Continue to Space Packet Processing
            pass

        return farm_result
    
        
sat = Satellite()

# Initial State
sat.farm.VR = 0
sat.farm.current_state = "S1"

# TC Transfer Frame — 42 Bytes
frame = bytes.fromhex(
    "00 00 00 29 00" +      # Primary Header: Type-AD, N(S)=0
    "00 " * 35    +        # Data Field مؤقت
    "00 00"               # FECF مؤقت
)

result = sat.receive_tc(frame=frame)

print("Result:", result)
print("State:", sat.farm.current_state)
print("V(R):", sat.farm.VR)


    # # Snapshot
    # def generate_clcw(self, virtual_channel_id=0):

    #     self.clcw.Lockout = self.farm.lockout_flag
    #     self.clcw.Wait = self.farm.wait_flag
    #     self.clcw.Retransmit = self.farm.retransmit_flag

    #     self.clcw.FARM_B_Counter = self.farm.FARM_B_counter
    #     self.clcw.Report_Value = self.farm.VR

    #     self.clcw.VCID = virtual_channel_id

    #     return self.clcw.pack() 

    
    # def get_split_packet_stream(self):


    #     # frame 1 and 2 testing scenarios are [15.17.18.19.20.21.22]
    #     frame_1 = bytes.fromhex(
    #         "1A CF FC 1D "                    
    #         "02 A0 01 00 00 00 "  #(version | sid | vcid | ocf) master channel | virtual  channel | data field status         
    #         "01 90 40 01 00 03 00 44 55 66 "  #data field | app data 400 first 
    #         "01 90 00 02 00 03 00 22 00 00 " # 400 continue 
    #         "00 64 C0 00 00 03 00 11 22 33 " #unsegment 
    #         "AD BF"                          
    #     )
        
    #     frame_2 = bytes.fromhex(
    #         "1A CF FC 1D "                   
    #         "02 A0 01 01 00 00"             
    #         "01 90 80 03 00 03 BB CC DD EE" # 400 last 
    #         "00 64 C0 03 00 03 01 77 88 99 " #continue without previous packet 
    #         "07 FF C0 00 00 03 00 00 00 00 " #2047 case 2 or 7 error
    #         "B7 0C"                          
    #     )

    #     # testing scenario [9]
    #     frame_3 = bytes.fromhex(
    #         "1A CF FC 1D "                   
    #         "02 A0 01 02 07 FE" #idle frame 2046          
    #         "01 90 80 03 00 03 BB CC DD EE" 
    #         "00 64 00 03 00 03 01 77 88 99 "  
    #         "07 FF C0 00 00 03 00 00 00 00 " 
    #         "80 29"                          
    #     )

    #     # testing scenarios [10.11.12.16] 
    #     frame_4 = bytes.fromhex(
    #         "1A CF FC 1D "                   # ASM
    #         "02 A2 01 00 00 00 "             # Header (VC Count = 0, FHP = 0)
    #         "00 64 C0 04 00 03 01 77 88 99 " # APID 100
    #         "01 2C C0 03 00 03 01 77 88 99 " # APID 300
    #         "01 F4 40 06 00 0F 00 11 22 00"    # APID 500 First part
    #         "31 A8"                          
    #     ) # Total 42 Bytes

    #     frame_5 = bytes.fromhex(
    #         "1A CF FC 1D "                   
    #         "02 A2 01 01 07 FF "             
    #         "33 44 55 66 77 88 99 AA BB CC " # Data
    #         "00 00 00 00 00 00 00 00 00 00 " 
    #         "00 00 00 00 00 00 00 00 00 00 "
    #         "DF F9"                          # FECF
    #     ) # Total 42 Bytes

    #     frame_6 = bytes.fromhex(
    #         "1A CF FC 1D "                   # ASM
    #         "02 A2 01 02 00 03 "             # Header (VC Count = 2, FHP = 3)
    #         "DD EE FF "                      # 3 bytes to complete APID 500
    #         "00 64 C0 05 00 03 00 11 22 33 " # APID 100
    #         "07 FF C0 01 00 03 00 00 00 00 " # IDLE Packet
    #         "00 00 00 00 00 00 00 "
    #         "4A 28"                          # FECF
    #     ) 

    #     # testing scenario [13.14]
    #     frame_7 = bytes.fromhex(
    #         "1A CF FC 1D "                   
    #         "02 A1 01 02 00 0A" 
    #         "00 00 00 00 00 00 00 00 00 00 "         
    #         # "01 90 80 03 00 03 BB CC DD EE" 
    #         "00 64 C0 03 00 03 01 77 88 99 " # APID 100 
    #         "01 90 C0 00 00 03 00 00 00 00 " # APID 300
    #         "23 F9"                          
    #     )

    #     frame_8 = bytes.fromhex(
    #         "1A CF FC 1D "                   
    #         "02 A1 01 03 00 00" #idle frame 2046          
    #         "01 90 C0 03 00 03 BB CC DD EE" 
    #         "00 64 C0 04 00 03 01 77 88 99 "  
    #         "07 FF C0 00 00 03 00 00 00 00 " 
    #         "1D 27"                          
    #     )

    #     # testing scenario [6. and 8 if it's between the first nd second frame
    #     # also 7 when we change the vcid counter]
    #     frame_9 = bytes.fromhex(
    #         "1A CF FC 1D "                   
    #         "02 A1 01 05 00 00" #idle frame 2046          
    #         "00 64 C0 01 00 03 BB CC DD EE" 
    #         "00 64 C0 02 00 03 01 77 88 99 "  
    #         "07 FF C0 00 00 03 00 00 00 00 " 
    #         "E1 98"                          
    #     )

        
    #     approved_test = frame_1 + frame_2 + frame_3 + frame_4 + frame_5 + frame_6 + frame_7 + frame_8 + frame_9 
    #     return  approved_test