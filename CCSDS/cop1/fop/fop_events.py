# FOP-1 Event Classification

class FOPEventsMixin:  

    def process_frame(self,clcw=None,is_timer_expired=None, transfer_request=None, directive=None, lower_layer_response=None):

        event = None

        if clcw is not None:

            nr = clcw["Report_Value"]
            vs = self.Transmitter_Frame_Sequence_Number
            nnr = self.Expected_Acknowledgement_Frame_Sequence_Number
            
            # based on 5.3.2.1 CLCW Arrival cop and vcid must be check before FOP-1 State Table [events]
            # 4.2.1.5
            if not clcw["cop"] == 0b01:
                print("wrong cop")
                return
            
            # 4.2.1.6
            # if not clcw["VCID"] == frame["VCID"]:
            #     print("wrong VCID")
            #     return
            if clcw["VCID"] != self.VCID:
                print("wrong VCID")
                return
        
            # 4.2.1.3
            if not clcw["clcw_version"] == 0b00:
                print("wrong clcw_version")
                return
        
            # 4.2.1.2
            if not clcw["control_type"] == 0:
                event = "E15"
        
            if clcw["Lockout"] == 0 and event is None:
                if nr == vs:
                    if clcw["Retransmit"] == 0 :
                        if clcw["Wait"] == 0:
                            if nr == nnr:
                                event = "E1"
                            elif nr != nnr:
                                event = "E2"
                                
                        elif clcw["Wait"] == 1:
                            event = "E3"
                    elif clcw["Retransmit"] == 1 :
                        event = "E4" 
                
                elif nr < vs and nr >= nnr:
                    if clcw["Retransmit"] == 0 :
                        if clcw["Wait"] == 0:
                            if nr == nnr:
                                event = "E5"
                            elif nr < nnr or nr > nnr:
                                event = "E6"
                        else:
                            event = "E7"
                    elif clcw["Retransmit"] == 1 :
                        if self.Transmission_Limit == 1:
                                if nr < nnr or nr > nnr: 
                                    event = "E101"
                                elif nr == nnr:  
                                    event = "E102" 
                        elif self.Transmission_Limit > 1: 
                            if nr < nnr or nr > nnr: 
                                if clcw["Wait"] == 0:
                                    event = "E8"
                                else:
                                    event = "E9"
                            elif nr == nnr:
                                if self.Transmission_Count < self.Transmission_Limit:
                                    if clcw["Wait"] == 0:
                                        event = "E10"
                                    else:
                                        event = "E11"
                                elif self.Transmission_Count >= self.Transmission_Limit:  
                                    if clcw["Wait"] == 0:
                                        event = "E12"
                                    else:
                                        event = "E103"  
                elif nr < nnr or nr > vs:
                    event = "E13"
            elif clcw["Lockout"] == 1 and event is None:
                event = "E14"

        elif is_timer_expired:
            if self.Transmission_Count < self.Transmission_Limit:
                if self.Timeout_Type == 0:
                    event = "E16"
                elif self.Timeout_Type == 1:
                    event = "E104"
            elif self.Transmission_Count >= self.Transmission_Limit:
                if self.Timeout_Type == 0:
                    event = "E17"
                elif self.Timeout_Type == 1:
                    event = "E18"


        elif transfer_request is not None:
            if transfer_request["service_type"] == "AD":
                if self.Wait_Queue[0] is None: # empty
                    event = "E19"
                else: # not empty
                    event = "E20"
            elif transfer_request["service_type"] == "BD":
                if self.BD_Out_Flag == "Ready":
                    event = "E21"
                elif self.BD_Out_Flag == "Not_Ready":
                    event = "E22"

        elif directive is not None:
            directive_type = directive["type"]
            if directive_type == "init_ad_without_clcw_check":
                event = "E23"
            elif directive_type == "init_ad_with_clcw_check":
                event = "E24"
            elif directive_type == "init_ad_with_unlock":
                if self.BC_Out_Flag == "Ready":
                    event = "E25"
                elif self.BC_Out_Flag == "Not_Ready":
                    event = "E26"
            elif directive_type == "init_ad_with_set_vr":
                if self.BC_Out_Flag == "Ready":
                    event = "E27"
                elif self.BC_Out_Flag == "Not_Ready":
                    event = "E28"
            elif directive_type == "terminate_ad":
                event = "E29"
            elif directive_type == "resume_ad":
                if self.Suspend_State == 0:
                    event = "E30"
                elif self.Suspend_State == 1:
                    event = "E31"
                elif self.Suspend_State == 2:
                    event = "E32"
                elif self.Suspend_State == 3:
                    event = "E33"
                elif self.Suspend_State == 4:
                    event = "E34"
            elif directive_type == "set_vs": # Set V(S) to V*(S) 
                event = "E35"
            elif directive_type == "set_sliding_window_width":
                event = "E36"
            elif directive_type == "set_t1_initial":
                event = "E37"
            elif directive_type == "set_transmission_limit":
                event = "E38"
            elif directive_type == "set_timeout_type":
                event = "E39"
            else:
                event = "E40"  

        elif lower_layer_response is not None:
            if lower_layer_response == "AD_Accept":
                event = "E41"
            elif lower_layer_response == "AD_Reject":
                event = "E42"
            elif lower_layer_response == "BC_Accept":
                event = "E43"
            elif lower_layer_response == "BC_Reject":
                event = "E44"
            elif lower_layer_response == "BD_Accept":
                event = "E45"
            elif lower_layer_response == "BD_Reject":
                event = "E46"


        if event is None:
            return None

        self.event_actions(event, directive)
        self.transition_state(event)

        nr = clcw["Report_Value"] if clcw is not None else None # Expected Frame

        # check fdu from higher procedure not wait queue 
        # راجعي هذا
        fdu = (
            transfer_request.get("fdu")
            if transfer_request is not None else None
        )

        actions = self.queue_logic(fdu=fdu, nr=nr)

        self.dispatch_actions(actions)

        if self.pending_alert_reason is not None:
            reason = self.pending_alert_reason
            self.pending_alert_reason = None
            self.alert(reason)

        return event, actions