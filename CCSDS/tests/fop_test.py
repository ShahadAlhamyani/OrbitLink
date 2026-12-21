from cop1.fop.FOP import FOP
from cop1.procedures.higher import HigherProcedures
from cop1.procedures.lower import LowerProcedures
from cop1.procedures.management import Management


fop = FOP()
higher = HigherProcedures(fop)
lower = LowerProcedures(fop)
management = Management(fop)


fop.register_action_handler(
    "positive_confirm",
    higher.positive_confirm
)
fop.register_action_handler(
    "accept_FDU",
    higher.accept_FDU
)
fop.register_action_handler(
    "transmit_AD", 
    lower.transmit_AD
)
fop.register_action_handler(
    "directive_confirm",
    management.confirm
)

fop.register_action_handler(
    "management_alert",
    management.alert
)

fop.register_action_handler(
    "transmit_BD",
    lower.transmit_BD
)

fop.register_action_handler(
    "negative_confirm", higher.negative_confirm
)

fop.register_action_handler(
    "reject_FDU", higher.reject_FDU
)

fop.register_action_handler(
    "directive_reject",
    management.reject
)
fop.register_action_handler("transmit_BC", lower.transmit_BC)

fop.register_action_handler("abort", lower.abort)


# 1. Initial State
fop.State = "S5"
fop.Timer_Initial_Value = 5
fop.Suspend_State = 0
fop.Transmitter_Frame_Sequence_Number = 4  # V(S)
fop.Expected_Acknowledgement_Frame_Sequence_Number = 3  # NN(R)
fop.FOP_Sliding_Window_Width = 1
# fop.timer_active = True
fop.Wait_Queue = [None]
# fop.AD_Out_Flag = "Not_Ready"
fop.BC_Out_Flag = "Not_Ready"
fop.retransmit_flags = [True, False, False, False]
fop.Sent_Queue = [
    # {"type": "AD", "N(S)": 2, "FDU": b"\x11"},
    {'type': 'BC', 'command': 'Set V(R)', 'value': 7},
    None,
    None,
    None
]
fop.Transmission_Limit = 2
fop.Transmission_Count = 2
fop.timer_active = False
fop.Timeout_Type = 0


# fop.Wait_Queue = [None]
# fop.Sent_Queue = [None] * 4


# 2. CLCW Input
clcw = {
    "Report_Value": 5, # N(R) 
    "cop": 0b01,
    "VCID": 1,
    "clcw_version": 0b00,
    "control_type": 0,
    "Lockout": 1,
    "Retransmit": 1,
    "Wait": 1
}


# 3. Before Test
print("===== BEFORE TEST =====")
print("State:", fop.State)
print("V(S):", fop.Transmitter_Frame_Sequence_Number)
print("NN(R):", fop.Expected_Acknowledgement_Frame_Sequence_Number)
print("Wait_Queue:", fop.Wait_Queue)
print("Sent_Queue:", fop.Sent_Queue)
print("AD_Out_Flag:", fop.AD_Out_Flag)
print("Transmission_Count:", fop.Transmission_Count)
print("Timer:", fop.timer_active)
print("K:", fop.FOP_Sliding_Window_Width)
print("Timeout_Type:",fop.Timeout_Type)


# # 4. Run Test
# event, actions = fop.process_frame(clcw=clcw)
# event, actions = fop.process_frame(is_timer_expired=True)
# Execute
# event, actions = management.send_directive({"type": "Initiate AD Service"})
# event, actions = higher.send_fdu(b"\x33")
# event, actions = fop.process_frame( transfer_request={ "service_type": "BD", "fdu": b"\x33"})
# event, actions = management.send_directive({"type": "resume_ad"})
# event, actions = management.send_directive({ "type": "invalid_directive"})
event, actions = fop.process_frame(
   lower_layer_response="BD_Reject"
)
# # 5. Expected Results
# assert event == "E1"
# assert fop.State == "S1"
# assert actions == []
# assert fop.Wait_Queue == [None]
# assert fop.Sent_Queue == [None] * 4



# 5. After Test
print("\n===== AFTER TEST =====")
print("Event:", event)
print("State:", fop.State)
print("Actions:", actions)
print("V(S):", fop.Transmitter_Frame_Sequence_Number)
print("NN(R):", fop.Expected_Acknowledgement_Frame_Sequence_Number)
print("Wait_Queue:", fop.Wait_Queue)
print("Sent_Queue:", fop.Sent_Queue)
print("AD_Out_Flag:", fop.AD_Out_Flag)
print("Transmission_Count:", fop.Transmission_Count)
print("Timer:", fop.timer_active)
print("Management Confirmations:", management.confirmations)
print("Management Alerts:", management.alerts)
print("Lower transmitted frames", lower.transmitted_frames)
print("Suspend_State:", fop.Suspend_State)
print("BD_Out_Flag:",fop.BD_Out_Flag)
print("BC_Out_Flag:",fop.BC_Out_Flag)
print("fop.Suspend_State:",fop.Suspend_State)
print("K:", fop.FOP_Sliding_Window_Width)
print("Management Rejections:", management.rejections)
print("T1 Initial Value:", fop.Timer_Initial_Value)
print("Transmission_Limit:", fop.Transmission_Limit)
print("Timeout_Type:",fop.Timeout_Type)
# print("Test Passed")

