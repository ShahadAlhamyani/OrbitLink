from synchronization.cadu import cadu
from cop1.fop.FOP import FOP
from cop1.procedures.higher import HigherProcedures
from cop1.procedures.lower import LowerProcedures
from cop1.procedures.management import Management
from cop1.CLCW import CLCW
from cop1.procedures.handler_registration import register_action_handlers


class GroundStation:


    def __init__(self,interface):
        self.fop = FOP()
        self.higher = HigherProcedures(self.fop)
        self.lower = LowerProcedures(self.fop, self.send_tc)
        self.management = Management(self.fop)
        self.clcw = CLCW()
        self.interface = interface
        register_action_handlers(
            self.fop, 
            self.higher, 
            self.lower, 
            self.management)


    # =========================
    # TC — Uplink
    # =========================

    def send_tc(self, tc_frame):

        return self.interface.send_tc(tc_frame) # Direct Method Call

    # =========================
    # TM — Downlink
    # =========================

    def process_downlink_stream(self, data_stream):
          
        print(f"[GroundStation] CADU Received | {data_stream.hex()}")

        cadu(data_stream,self.receive_clcw)

    # =========================
    # CLCW — Downlink | For closed loop
    # =========================

    def receive_clcw(self, clcw):

        print(f"[GroundStation] CLCW Received | 0x{clcw:08X}")
        self.clcw.unpack(clcw)
        clcw_data = {
            "Report_Value": self.clcw.Report_Value,
            "VCID": self.clcw.VCID,
            "cop": self.clcw.cop,
            "clcw_version": self.clcw.clcw_version,
            "control_type": self.clcw.control_type,
            "Lockout": self.clcw.Lockout,
            "Wait": self.clcw.Wait,
            "Retransmit": self.clcw.Retransmit
        }
        return self.fop.process_frame(clcw=clcw_data)