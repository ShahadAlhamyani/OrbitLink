# FOP-1 Actions by Event

class FOPActionsMixin:

    def event_actions(self, event,directive=None):  
        print(f"[FOP] Event: {event} | State: {self.State}")
        if event == "E1":
            if self.State in ["S2","S3"]:
                self.alert("synch")
            elif self.State == "S4":
                # print("Confirm: Initiate AD Service") # Management Function
                self.dispatch_actions([
                (
                    "directive_confirm",
                    {
                        "directive": "Initiate AD Service",
                        "result": "positive"
                    }
                )
            ])
                self.timer_active = False 
            elif self.State == "S5":
                # print("Confirm: Initiate AD Service") # Management Function 
                self.dispatch_actions([
                (
                    "directive_confirm",
                    {
                        "directive": "Initiate AD Service",
                        "result": "positive"
                    }
                )
            ])
                self.release_bc_copy = True
                self.timer_active = False

        elif event == "E2":
            if self.State in ["S1", "S2", "S3"]:
                self.remove_acknowledged_frames = True # need N(R)
                self.timer_active = False
                self.look_for_fdu = True #5.2.10

        elif event == "E3":
            if self.State in ["S1","S2","S3","S4","S5"]:
                self.alert("CLCW")

        elif event == "E4":
            if self.State in ["S1","S2","S3","S4"]:
                self.alert("synch")

        elif event == "E5":
            if self.State in ["S2", "S3"]:
                self.alert("synch")

        elif event == "E6":
            if self.State in ["S1", "S2", "S3"]:
                self.remove_acknowledged_frames = True
                self.look_for_fdu = True

        elif event == "E7":
            if self.State in ["S1", "S2", "S3"]:
                self.alert("CLCW")

        elif event == "E8":
            if self.State in ["S1", "S2", "S3"]:
                self.remove_acknowledged_frames = True
                self.initiate_ad_retransmission = True
                self.look_for_fdu = True

        elif event == "E101":
            if self.State in ["S1", "S2", "S3"]:
                self.remove_acknowledged_frames = True
                self.pending_alert_reason = "limit"
                
        elif event == "E102":
            if self.State in ["S1", "S2", "S3"]:
                self.alert("limit") # need to add it in alert method

        elif event == "E9":
            if self.State in ["S1", "S2", "S3"]:
                self.remove_acknowledged_frames = True

        elif event == "E10":
            if self.State in ["S1", "S3"]:
                self.initiate_ad_retransmission = True
                self.look_for_fdu = True

        elif event == "E13":
            if self.State in ["S1", "S2", "S3", "S4"]:
                self.alert("NN(R)") # need to add it in alert method

        elif event == "E14":
            if self.State in ["S1", "S2", "S3", "S4"]:
                self.alert("Lockout") # need to add it in alert method

        elif event == "E15":
            if self.State in ["S1", "S2", "S3", "S4", "S5"]:
                self.alert("CLCW")

        elif event == "E16":
            if self.State in ["S1", "S2"]:
                self.initiate_ad_retransmission = True
                self.look_for_fdu = True

            elif self.State == "S4":
                self.alert("T1") # need to add it in alert method

            elif self.State == "S5":
                self.initiate_bc_retransmission = True
                self.look_for_directive = True

        elif event == "E104":
            if self.State in ["S1", "S2"]:
                self.initiate_ad_retransmission = True
                self.look_for_fdu = True

            elif self.State == "S4":
                self.Suspend_State = 4
                self.suspend_requested = True

            elif self.State == "S5":
                self.initiate_bc_retransmission = True
                self.look_for_directive = True

        elif event == "E17":
            if self.State in ["S1", "S2", "S3", "S4", "S5"]:
                self.alert("T1") # need to add it in alert method

        elif event == "E18":
            if self.State in ["S1", "S2", "S3", "S4"]:
                self.Suspend_State = int(self.State[1:]) # return to this 
                self.suspend_requested = True

            elif self.State == "S5":
                self.alert("T1") # need to add it in alert method

        elif event == "E19":
            if self.State in ["S1", "S2"]:
                self.add_to_wait_queue = True
                self.look_for_fdu = True

            elif self.State == "S3":
                self.add_to_wait_queue = True

            else:
                print("Reject: AD Transfer Request")


        elif event == "E20":
            print("Reject: Wait Queue is not empty")


        elif event == "E21":
            print("Accept: BD Transfer Request")
            self.transmit_bd_frame = True


        elif event == "E22":
            print("Reject: BD_Out_Flag is Not_Ready")


        elif event == "E23":
            if self.State == "S6":
                print("[FOP] Accept | Initiate AD Service")
                self.initialize_requested = True
                self.confirm_initiate_ad = True
            else:
                print("Reject: Initiate AD Service")


        elif event == "E24":
            if self.State == "S6":
                print("[FOP] Accept | Initiate AD Service")
                self.initialize_requested = True
                self.timer_active = True
            else:
                print("Reject: Initiate AD Service")


        elif event == "E25":
            if self.State == "S6":
                print("[FOP] Accept | Initiate AD Service")
                self.initialize_requested = True
                self.transmit_unlock_bc = True
            else:
                print("Reject: Initiate AD Service")


        elif event == "E26":
            print("Reject: BC_Out_Flag is Not_Ready")


        elif event == "E27":
            if self.State == "S6":
                print("[FOP] Accept | Initiate AD Service")
                self.initialize_requested = True

                # Set V(S) and NN(R) to V*(R).
                self.Transmitter_Frame_Sequence_Number = directive["value"]
                self.Expected_Acknowledgement_Frame_Sequence_Number = directive["value"]

                # Request transmission of Set V(R) Type-BC Frame.
                self.pending_set_vr_value = directive["value"]
                self.transmit_set_vr_bc = True
            else:
                print("Reject: Initiate AD Service")


        elif event == "E28":
            print("Reject: BC_Out_Flag is Not_Ready")


        elif event == "E29":
            print("[FOP] Accept | Terminate AD Service")

            if self.State in ["S1", "S2", "S3", "S4", "S5"]:
                self.alert("term")
            self.confirm_terminate_ad = True


        elif event == "E30":
            print("Reject: Resume AD Service")


        elif event in ["E31", "E32", "E33", "E34"]:
            if self.State == "S6":
                print("Accept: Resume AD Service")
                self.resume_requested = True

        elif event == "E35":
            if self.State == "S6" and self.Suspend_State == 0:
                print("Accept: Set V(S)")

                self.Transmitter_Frame_Sequence_Number = directive["value"]
                self.Expected_Acknowledgement_Frame_Sequence_Number = directive["value"]

                self.confirm_set_vs = True
            else:
                print("Reject: Set V(S)")


        elif event in ["E36", "E37", "E38", "E39"]:

            value = directive["value"]

            if event == "E36":
                self.FOP_Sliding_Window_Width = value

            elif event == "E37":
                self.Timer_Initial_Value = value

            elif event == "E38":
                self.Transmission_Limit = value

            elif event == "E39":
                self.Timeout_Type = value

            # Send Positive Confirm to Management
            self.pending_directive_response = (
                "directive_confirm",
                {
                    "directive": directive["type"],
                    "result": "positive"
                }
            )


        elif event == "E40":

            # Reject invalid directive
            self.pending_directive_response = (
                "directive_reject",
                {
                    "directive": directive["type"],
                    "reason": "invalid_directive"
                }
            )


        elif event == "E41":
            self.AD_Out_Flag = "Ready"

            if self.State in ["S1", "S2"]:
                self.look_for_fdu = True


        elif event == "E42":
            self.alert("LLIF") 


        elif event == "E43":
            self.BC_Out_Flag = "Ready"

            if self.State == "S5":
                self.look_for_directive = True


        elif event == "E44":
            self.alert("LLIF")


        elif event == "E45":
            self.BD_Out_Flag = "Ready"
            print("[FOP] Accept | BD Transfer Request")


        elif event == "E46":
            self.alert("LLIF")
                