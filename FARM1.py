# from CLCW import parse_clcw
# from tc_frame import Transfer_TC


# Frame Acceptance Report Mechanism

class FARM1:
    def __init__(self):
        # Persistent State Variables
        self.VR = 0
        self.FARM_B_counter = 0  
        self.current_state = "S1" # S1: OPEN, S2: WAIT, S3: LOCKOUT
        self.lockout_flag = 0
        self.wait_flag = 0
        self.retransmit_flag = 0
        self.pw = 4
        self.nw = 4

    def transition_state(self, event_number):
        
        old_state = self.current_state

        if event_number == "E5":
            if self.current_state in ["S1", "S2"]:
                self.current_state = "S3"  

        elif event_number == "E7": 
            if self.current_state in ["S3", "S2"]: 
                self.current_state = "S1"  

        elif event_number == "E2": 
            if self.current_state in ["S1"]: 
                self.current_state = "S2"  

        elif event_number in ["E8", "E10"]: 
            if self.current_state in ["S2"]: 
                self.current_state = "S1"

        return f"Transition: {old_state} -> {self.current_state} via {event_number}"                                             

    

    # -----------------------------------------------------------------
    # 2. CLCW Generation  delete after connecting the clcw
    # -----------------------------------------------------------------
    # def generate_clcw(self, virtual_channel_id=0):
    #     return {
    #         "control_word_type": 0,
    #         "clcw_version_number": 0,
    #         "status_field": 0,
    #         "cop_in_effect": 1,
    #         "virtual_channel_id": virtual_channel_id,
    #         "reserved_flags": 0,
    #         "flags": {
    #             "no_rf_avail": 0,
    #             "no_bit_lock": 0,
    #             "lockout_flag": self.lockout_flag,
    #             "wait_flag": self.wait_flag,
    #             "retransmit_flag": self.retransmit_flag
    #         },
    #         "farm_b_counter": self.FARM_B_counter,
    #         "reserved_spare": 0,
    #         "report_value_VR": self.VR
    #     }

    # -----------------------------------------------------------------
    # 3. Main Pipeline Process Frame
    # -----------------------------------------------------------------
    def process_frame(self, tc_frame=None, is_buffer_available=True, is_valid_frame=True, is_buffer_release=False, is_clcw_time=False):
        
        # 6.3.3 [Table 6-1] 
        event = None

        if not is_valid_frame:
            event = "E9"
        elif is_buffer_release:
            event = "E10"
        elif is_clcw_time:
            event = "E11"
        elif tc_frame is not None:
            # (TC Frame Events: E1 - E8)
            ns = tc_frame["frame_sequence_number"]
            bypass = tc_frame["bypass_flag"]
            control = tc_frame["control_flag"]
            cmd_type = tc_frame.get("command_type", None)

            # if the number outside the range | % 256 means rollover
            is_in_pos_window = ns in [(self.VR + i) % 256 for i in range(self.pw)]
            is_in_neg_window = ns in [((self.VR - 1 - i) % 256) for i in range(self.nw)]

            # Type-A 
            if bypass == 0 and control == 0:
                if ns == self.VR:
                    event = "E1" if is_buffer_available else "E2"
                elif ns > self.VR and ns <= (self.VR + self.pw - 1):
                    event = "E3"
                elif ns < self.VR and ns >= (self.VR - self.nw):
                    event = "E4"
                # elif ns > (self.VR + self.pw - 1) and ns < (self.VR - self.nw):
                elif not is_in_pos_window and not is_in_neg_window:
                    event = "E5"

            # Type-B / Control Frames
            elif bypass == 1 and control == 0: # Type-BD
                event = "E6"
            elif bypass == 1 and control == 1: # Type-BC
                if cmd_type == "UNLOCK":
                    event = "E7"
                elif cmd_type == "SET_VR":
                    event = "E8"

        if event is None:
            return None


        action_result = self.event_actions(event, tc_frame)


        self.transition_state(event)

        # process_frame can hanndle E11
        # if event == "E11":
            # return self.generate_clcw()

        return {"Event": event,
                "Current_State":self.current_state,
                "action_result":action_result,} # Nested Dictionary | "action_result": {"accepted": True}



    def event_actions(self, event, tc_frame):
        
        
        # 6.3.3 [Table 6-1] 
        if event == "E1":
            if self.current_state == "S1":
                self.VR = (self.VR + 1) % 256
                self.retransmit_flag = 0
                return  {"accepted":True} 
            
            elif self.current_state == "S3": 
                return  {"accepted":False} 
            elif self.current_state == "S2": 
                return  {"accepted":None}    

        elif event == "E2":
            if self.current_state == "S1":
                self.wait_flag = 1
                self.retransmit_flag = 1
                return  {"accepted":False} 

        elif event == "E3":
            if self.current_state == "S1":
                # self.wait_flag = 1 was not mentioned in the table
                self.retransmit_flag = 1
                return  {"accepted":False} 

        elif event == "E5":
            if self.current_state in ["S1", "S2"]:
                self.lockout_flag = 1
                return  {"accepted":False} 

        elif event == "E6":
            self.FARM_B_counter = (self.FARM_B_counter + 1) % 256
            return {"accepted":True}

        elif event == "E7":
            self.FARM_B_counter = (self.FARM_B_counter + 1) % 256
            self.retransmit_flag = 0
            if self.current_state in ["S2", "S3"]:
                self.wait_flag = 0
            if self.current_state == "S3":
                self.lockout_flag = 0

        elif event == "E8":
            self.FARM_B_counter = (self.FARM_B_counter + 1) % 256
            if self.current_state in ["S1", "S2"]:
                self.retransmit_flag = 0
                #self.wait_flag = 0
                self.VR = tc_frame["new_vr_value"]
            if self.current_state == "S2":
                self.wait_flag = 0    

        elif event == "E10":
            if self.current_state in ["S2", "S3"]:
                self.wait_flag = 0

        elif event == "E4" or event == "E9": 
            return  {"accepted":False}       





farm = FARM1()

# N(S) received frame
# V(R) expected frame

# Setup |FARM-1 status prior to testing
farm.VR = 255
farm.pw = 4
farm.nw = 4
farm.current_state = "S1"
farm.wait_flag = 0
farm.retransmit_flag = 0
farm.lockout_flag = 0
farm.FARM_B_counter = 255


print("Before:")
print("State:", farm.current_state)
print("VR:", farm.VR)
print("lockout_flag:",farm.lockout_flag)
print("wait_flag:",farm.wait_flag)
print("retransmit_flag:",farm.retransmit_flag)

# Frame arrived at FARM-1 | Send Type-BD with N(S)=3 
result = farm.process_frame(
    tc_frame={
        "frame_sequence_number": 255, # N(S)
        "bypass_flag": 1,
        "control_flag": 0,
        # "lockout_flag": 1,
        # "FARM_B_counter": 0, 
        # "command_type": "SET_VR",
        # "new_vr_value":20,
    },
   is_buffer_available=True
    # is_valid_frame=True,
    # is_buffer_release=True    
)

print("\nAfter:")
print("Result:", result)
print("State:", farm.current_state)
print("VR:", farm.VR)
print("Wait_Flag:", farm.wait_flag)
print("Retransmit_Flag:", farm.retransmit_flag)
print("Lockout_Flag:", farm.lockout_flag) 
print("FARM_B_counter:", farm.FARM_B_counter) 

# result = farm.generate_clcw()

# print("CLCW Report:")
# print(result)