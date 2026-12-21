# FOP-1 Wait and Sent queues and flags

class FOPQueueMixin:
     #--------------------------------------------------------------
        ############need my personal review gpt did it#################
        #--------------------------------------------------------------
        def queue(self, fdu=None, acceptance_flag=False,
              Add_to_Wait_Queue=False):
    
            if Add_to_Wait_Queue:
                if self.Wait_Queue[0] is None:
                    self.Wait_Queue[0] = fdu
    
            elif acceptance_flag:
                if self.Wait_Queue[0] is not None:
                    fdu = self.Wait_Queue[0]
                    self.Wait_Queue[0] = None
                    return fdu
    
            return None
    
    
        def purge_sent_queue(self):
    
            for i in range(4):
                self.Sent_Queue[i] = None
                self.retransmit_flags[i] = False
    
    
        #--------------------------------------------------------------
        ############need my personal review gpt did it#################
        #--------------------------------------------------------------
        def queue_logic(self, fdu=None, nr=None):
    
            actions = []


            # 5.2.14 | Initialize AD Service
            if self.initialize_requested:

                # Notify Higher about outstanding AD frames
                for frame in self.Sent_Queue:
                    if frame is not None:
                        if frame["type"] == "AD":
                            actions.append(("negative_confirm", frame.copy()))

                # Reject any FDU still waiting
                if self.Wait_Queue[0] is not None:
                    actions.append(("reject_FDU", self.Wait_Queue[0]))

                # Initialize queues and variables
                self.purge_sent_queue()
                self.Wait_Queue[0] = None

                self.Transmission_Count = 1
                self.Suspend_State = 0

                self.initialize_requested = False

                # E23 confirms immediately; E24/E25 do not
                if self.confirm_initiate_ad:
                    actions.append((
                        "directive_confirm",
                        {
                            "directive": "init_ad_without_clcw_check",
                            "result": "positive"
                        }
                    ))
                    self.confirm_initiate_ad = False
    
            # 5.1.4 | when Receive Request to Transfer FDU E19 Add to Wait_Queue 
            if self.add_to_wait_queue:
                self.queue(fdu, Add_to_Wait_Queue=True)
                self.add_to_wait_queue = False # Reset the action flag to prevent repeated execution. 
    
    
            
            # 2. Remove acknowledged AD Frames
            if self.remove_acknowledged_frames:
                if nr is None:
                    raise ValueError("N(R) is required")
    
                # N(R): Received Report Value from CLCW
                received_nr = nr
    
                # NN(R): Expected Acknowledgement Sequence Number in FOP-1
                old_nnr = self.Expected_Acknowledgement_Frame_Sequence_Number
    
                # Number of newly acknowledged AD Frames
                acknowledged_count = (received_nr - old_nnr) % 256
    
                ad_count = sum(
                    frame is not None and frame["type"] == "AD"
                    for frame in self.Sent_Queue
                )
    
                # #temp
                # print("acknowledged_count:", acknowledged_count)
                # print("ad_count:", ad_count)
                # print("Sent_Queue:", self.Sent_Queue)
                # E13
                if acknowledged_count > ad_count:
                    raise ValueError("Invalid N(R)")
    
                # 5.2.8
                for _ in range(acknowledged_count):
                    frame = self.Sent_Queue.pop(0)
                    self.Sent_Queue.append(None)
    
                    self.retransmit_flags.pop(0)
                    self.retransmit_flags.append(False)
    
                    actions.append(("positive_confirm", frame))
    
                if acknowledged_count > 0:
                    self.Expected_Acknowledgement_Frame_Sequence_Number = received_nr
                    self.Transmission_Count = 1
                
    
                self.remove_acknowledged_frames = False

            # E27 | Transmit Set V(R) BC Frame
            if self.transmit_set_vr_bc:

                frame = {
                    "type": "BC",
                    "command": "Set V(R)",
                    "value": self.pending_set_vr_value
                }

                index = self.Sent_Queue.index(None)
                self.Sent_Queue[index] = frame
                self.retransmit_flags[index] = False

                self.Transmission_Count = 1
                self.timer_active = True
                self.BC_Out_Flag = "Not_Ready"

                actions.append(("transmit_BC", frame.copy()))

                self.transmit_set_vr_bc = False
                self.pending_set_vr_value = None
    
        
            #  E1 | Release BC copy
            if self.release_bc_copy:
                for i, frame in enumerate(self.Sent_Queue):
                    if frame is not None and frame["type"] == "BC":
                        self.Sent_Queue.pop(i)
                        self.Sent_Queue.append(None)
    
                        self.retransmit_flags.pop(i)
                        self.retransmit_flags.append(False)
                        break
    
                self.release_bc_copy = False

             # E25 | Transmit Unlock Type-BC Frame
            if self.transmit_unlock_bc:

                frame = {
                    "type": "BC",
                    "command": "Unlock"
                }

                index = self.Sent_Queue.index(None)

                self.Sent_Queue[index] = frame
                self.retransmit_flags[index] = False

                self.Transmission_Count = 1
                self.timer_active = True
                self.BC_Out_Flag = "Not_Ready"

                actions.append(("transmit_BC", frame.copy()))

                self.transmit_unlock_bc = False
            # 5.2.7 | Initiate AD Retransmission
            if self.initiate_ad_retransmission:
                actions.append(("abort", "AD"))
    
                self.Transmission_Count += 1
                self.timer_active = True
    
                for i, frame in enumerate(self.Sent_Queue):
                    if frame is not None and frame["type"] == "AD":
                        self.retransmit_flags[i] = True
    
                self.initiate_ad_retransmission = False
    
            # 5.2.7 | Initiate BC Retransmission
            if self.initiate_bc_retransmission:
                actions.append(("abort", "BC"))
    
                self.Transmission_Count += 1
                self.timer_active = True
    
                for i, frame in enumerate(self.Sent_Queue):
                    if frame is not None and frame["type"] == "BC":
                        self.retransmit_flags[i] = True
    
                self.initiate_bc_retransmission = False
    
            # 5.2.9 | Look for Directive
            if self.look_for_directive:
                if self.BC_Out_Flag == "Ready":
                    for i, frame in enumerate(self.Sent_Queue):
                        if (frame is not None
                                and frame["type"] == "BC"
                                and self.retransmit_flags[i]):
    
                            self.retransmit_flags[i] = False
                            self.BC_Out_Flag = "Not_Ready"
                            actions.append(("transmit_BC", frame.copy()))
                            break
    
                self.look_for_directive = False
    
            # 5.2.10 | Look for FDU
            if self.look_for_fdu:
    
                if self.AD_Out_Flag == "Ready":
    
                    # Retransmissions have priority
                    retransmission_found = False
    
                    for i, frame in enumerate(self.Sent_Queue):
                        if (frame is not None
                                and frame["type"] == "AD"
                                and self.retransmit_flags[i]):
    
                            self.retransmit_flags[i] = False
                            self.AD_Out_Flag = "Not_Ready"
                            actions.append(("transmit_AD", frame.copy()))
    
                            retransmission_found = True
                            break
    
                    # Otherwise accept a new FDU
                    if not retransmission_found:
    
                        vs = self.Transmitter_Frame_Sequence_Number
                        nnr = self.Expected_Acknowledgement_Frame_Sequence_Number
                        k = self.FOP_Sliding_Window_Width
    
                        window_available = (vs - nnr) % 256 < k
    
                        if (window_available
                                and self.Wait_Queue[0] is not None
                                and None in self.Sent_Queue):
    
                            new_fdu = self.queue(
                                None, acceptance_flag=True
                            )
    
                            actions.append(("accept_FDU", new_fdu))
    
                            # 5.2.4 | Logical AD Frame for V1
                            frame = {
                                "type": "AD",
                                "N(S)": vs,
                                "FDU": new_fdu
                            }
    
                            queue_was_empty = all(
                                item is None for item in self.Sent_Queue
                            )
    
                            index = self.Sent_Queue.index(None)
                            self.Sent_Queue[index] = frame
                            self.retransmit_flags[index] = False
    
                            self.Transmitter_Frame_Sequence_Number = (vs + 1) % 256
    
                            if queue_was_empty:
                                self.Transmission_Count = 1
    
                            self.timer_active = True
                            self.AD_Out_Flag = "Not_Ready"
    
                            actions.append(("transmit_AD", frame.copy()))
    
                self.look_for_fdu = False
                
            # E21 | Transmit BD Frame
            if self.transmit_bd_frame:

                if fdu is None:
                    raise ValueError("BD FDU is required")

                bd_frame = {
                    "type": "BD",
                    "FDU": fdu
                }

                self.BD_Out_Flag = "Not_Ready"
                self.transmit_bd_frame = False

                actions.append(("accept_FDU", fdu))
                actions.append(("transmit_BD", bd_frame.copy()))

            # E29 | Confirm Terminate AD Service
            if self.confirm_terminate_ad:

                actions.append((
                    "directive_confirm",
                    {
                        "directive": "terminate_ad",
                        "result": "positive"
                    }
                ))

                self.confirm_terminate_ad = False

            # 5.2.17 | Resume AD Service — E31, E32, E33, E34
            if self.resume_requested:

                # Restart T1 Timer
                self.timer_active = True

                # Clear Suspend State
                self.Suspend_State = 0

                # Confirm Resume to Management
                actions.append((
                    "directive_confirm",
                    {
                        "directive": "resume_ad",
                        "result": "positive"
                    }
                ))

                # Reset action flag
                self.resume_requested = False

            # E35 | Confirm Set V(S) Directive
            if self.confirm_set_vs:

                actions.append((
                    "directive_confirm",
                    {
                        "directive": "set_vs",
                        "result": "positive"
                    }
                ))

                self.confirm_set_vs = False

            # E36-E40 | Management Directive Response
            if self.pending_directive_response is not None:

                actions.append(self.pending_directive_response)

                self.pending_directive_response = None
                
            return actions