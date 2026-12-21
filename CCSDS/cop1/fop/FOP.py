# Frame Operation Procedure-1 — Entry Point
from cop1.fop.fop_state import FOPStateMixin
from cop1.fop.fop_events import FOPEventsMixin
from cop1.fop.fop_actions import FOPActionsMixin
from cop1.fop.fop_queues import FOPQueueMixin
from cop1.fop.fop_alert import FOPAlertMixin
from cop1.fop.fop_dispatcher import FOPDispatcherMixin


class FOP(FOPStateMixin, FOPEventsMixin, FOPActionsMixin, FOPQueueMixin, FOPAlertMixin, FOPDispatcherMixin):

    def __init__(self):

        # Persistent State Variables
        self.State = "S6"
        self.Transmitter_Frame_Sequence_Number = 0
        self.Wait_Queue = [None] * 1
        self.Sent_Queue = [None] * 4

        self.AD_Out_Flag = "Ready"
        self.BD_Out_Flag = "Ready"
        self.BC_Out_Flag = "Ready"

        self.Expected_Acknowledgement_Frame_Sequence_Number = 0
        self.Timer_Initial_Value = 5
        self.Transmission_Limit = 3
        self.FOP_Sliding_Window_Width = 4
        self.Timeout_Type = 0
        self.Transmission_Count = 0
        self.Suspend_State = 0
        self.k = 4

        self.timer_active = False
        self.timer_started_at = 5
        self.VCID = 0

        # Sent Queue
        self.retransmit_flags = [False] * 4

        # Queue Logic Flags
        self.add_to_wait_queue = False
        self.remove_acknowledged_frames = False
        self.release_bc_copy = False
        self.initiate_ad_retransmission = False
        self.initiate_bc_retransmission = False
        self.transmit_bd_frame = False
        self.look_for_fdu = False
        self.look_for_directive = False

        # Other Event Action Flags
        self.transmit_unlock_bc = False
        self.transmit_set_vr_bc = False
        self.resume_requested = False
        self.suspend_requested = False
        self.initialize_requested = False
        self.confirm_initiate_ad = False
        self.confirm_terminate_ad = False
        self.confirm_set_vs = False
        self.pending_directive_response = None

        # Alert
        self.pending_initiate_ad_directive = False
        self.pending_alert_reason = None

        # Action Dispatcher
        self.action_handlers = {}