from tc_frame import TC
from FARM1 import FARM1
from CLCW import CLCW
from space_packet import space_packet
from telecommand_handler import telecommand_handler
from TCBuffer import TCBuffer

# Satellite core components are connected and partially verified.
# Pending: TC Buffer improvements and TM-CLCW integration.

class Satellite:
    def __init__(self, name="CubeSat"):
        self.name = name
        self.frame = TC()
        self.farm = FARM1()
        self.buffer = TCBuffer()
        self.clcw = CLCW(
                control_type=0,
                clcw_version=0,
                status_field=0,
                cop=1,
                VCID=0,
                reserved=0,
                No_RF_Available=0, # Physical Layer | Status of RF signal availability from the receiving system
                No_Bit_Lock=0, # Physical Layer | Status of bit synchronization at the receiving layer
                Reserved_2=0
            )    


    # Snapshot to send to clcw
    def generate_clcw(self, virtual_channel_id=0):
        # five of clcw variables are from FARM-1
        self.clcw.Lockout = self.farm.lockout_flag
        self.clcw.Wait = self.farm.wait_flag
        self.clcw.Retransmit = self.farm.retransmit_flag

        self.clcw.FARM_B_Counter = self.farm.FARM_B_counter
        self.clcw.Report_Value = self.farm.VR

        self.clcw.VCID = virtual_channel_id

        return self.clcw.pack() 


    def receive_tc(self, frame=None, is_buffer_release=False,is_clcw_time=False, auto_process=True):

        is_valid_frame=True # Default: no CRC failure; E10/E11 have no frame
        flags = None # same reason  E10, E11 does not have frame[flags]

        if frame is not None:
            # Satellite → TC.unpack()
            frame_data = self.frame.unpack(frame)

            is_valid_frame = frame_data["is_valid_frame"] # update its value from frame_data
            if frame_data["is_valid_frame"] is True: # those flags determains the TC frame type
                flags = {"control_flag": frame_data["control_flag"],
                        "bypass_flag":frame_data["bypass_flag"],
                        "frame_sequence_number":frame_data["frame_sequence_number"]}

                control_info = frame_data["control_type"] # if it's control command its info will be saved and added later to (flags) 
                
                # not all frames contain control commands
                # only update flags when control_info is available
                if control_info is not None:
                    flags.update(control_info)
            
        elif is_buffer_release == True or is_clcw_time == True: # E10 or E11
            pass # let it pass and self.farm.process_frame will process it 
        
        
        
        else:
            print("[WARNING] NO FARME!") 
            return None   

        # Get actual buffer availability
        is_buffer_available = self.buffer.is_available()

        # Satellite → TC.unpack() → FARM1.process_frame()
        farm_result = self.farm.process_frame(tc_frame = flags,is_buffer_available=is_buffer_available,
            is_valid_frame=is_valid_frame,is_buffer_release=is_buffer_release,
            is_clcw_time=is_clcw_time) # FARM1.process_frame = Satellite.receive_tc
            

        if farm_result is None:
            print("[WARNING] NO FARM EVENT!")
            return None

        event = farm_result["Event"]

        # Handle CLCW Event
        if event == "E11":
            return self.generate_clcw()


        # Check FARM Acceptance
        accepted = farm_result["action_result"]

        if accepted is None or accepted["accepted"] == False:
            return None

        # Frame Accepted | First path | Store accepted FDU
        if accepted["accepted"] is True:

            data_field = frame_data["data_field"]
            stored = self.buffer.store(data_field)

            if stored:
                print("[BUFFER] FDU stored successfully.")

                # Automatically deliver to higher procedures
                if auto_process:
                    self.process_buffer()

            else:
                print(
                    "[WARNING] Buffer unavailable. "
                    "FDU not stored."
                )

        return farm_result

        # [Deferred — Before COP-1 Integration]:
        # The current TCBuffer supports only one FDU and does not
        # distinguish between Type-AD and Type-BD.
        #
        # Required improvements:
        # - Separate AD and BD buffers, each with capacity for 3 FDUs.
        # - Implement FIFO processing with BD priority.
        # - Handle BD buffer overflow according to the selected V1 policy.
        # - Verify E2/E10 behavior and complete Accepted Path Test #47.
        #
        # Resume after FOP-1 Unit Testing.

    # Deliver buffered data to higher procedures
    def process_buffer(self):

        if self.buffer.is_available():
            print("[BUFFER] Empty.")
            return None

        # Retrieve FDU and free storage
        data_field = self.buffer.release()

        print("[BUFFER] FDU released.")

        # Notify FARM-1 when enough space becomes available
        if (
            self.farm.current_state == "S2"
            and self.buffer.is_available()
        ):
            self.receive_tc(is_buffer_release=True)

        # Process Space Packets
        packets = space_packet(data_field)

        if packets is not None:
            command = telecommand_handler(packets)
            return command

        return None

sat = Satellite()
frame = bytes.fromhex(
    "00 00 00 29 05" +      # Primary Header: Type-AD, N(S)=0
    "00 " * 35    +        # Data Field مؤقت
    "00 00"               # FECF مؤقت
)
sat.farm.VR = 5

result = sat.receive_tc(frame=frame)

print("FARM Result:", result)
print("Buffer:", sat.buffer.data)

sat.process_buffer()

print("Buffer after release:", sat.buffer.data)    
     
# # Initial State
# sat.farm.VR = 5
# sat.farm.wait_flag =0
# sat.farm.lockout_flag = 0
# sat.farm.current_state = "S1"
# sat.receive_tc(is_clcw_time=True)
# result = sat.receive_tc(is_clcw_time=True)
# print("CLCW:", hex(result))

# print("Result:", result)
# print("State:", sat.farm.current_state)
# print("V(R):", sat.farm.VR)
# print("Lockout Flag:", sat.farm.lockout_flag)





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