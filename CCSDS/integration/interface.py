class Interface:

    def __init__(self):
        self.satellite = None
        self.ground_station = None

    def connect_satellite(self, satellite):
        self.satellite = satellite

    def connect_ground_station(self, ground_station):
        self.ground_station = ground_station

    # =========================
    # TC — Ground → Satellite
    # =========================

    def send_tc(self, tc_frame):

        if self.satellite is None:
            return None

        return self.satellite.receive_tc(tc_frame) # Direct Method Call

    # =========================
    # TM — Satellite → Ground
    # =========================

    def send_tm(self, tm_stream):

        if self.ground_station is None:
            return None

        return self.ground_station.process_downlink_stream(tm_stream) # Direct Method Call

    # =========================
    # CLCW — Satellite → Ground
    # =========================

    def send_clcw(self, clcw):

        if self.ground_station is None:
            return None

        return self.ground_station.receive_clcw(clcw)