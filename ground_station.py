from cadu import cadu


class GroundStation:

    # =========================
    # TC — Uplink
    # =========================

    def send_tc(self, tc_frame, interface):

        return interface.send_tc(tc_frame)

    # =========================
    # TM — Downlink
    # =========================

    def process_downlink_stream(self, data_stream):

        print("==================================================")
        print("       GROUND STATION DOWNLINK RECEIVER           ")
        print("==================================================")

        cadu(data_stream)

    # =========================
    # CLCW — Downlink
    # =========================

    def receive_clcw(self, clcw):

        print("Received CLCW:", hex(clcw))