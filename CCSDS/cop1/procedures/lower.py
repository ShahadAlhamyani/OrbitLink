from transfer_frames.tc_frame_generator import tc_frame_generator

class LowerProcedures:

    def __init__(self,fop,send_tc_callback):
        self.fop = fop
        self.send_tc_callback = send_tc_callback
        self.transmitted_frames = []
        self.abort_frames = []

    # Lower → FOP-1
    def send_lower_layer_response(self, response):
       print(f"[Lower] Response | {response}")

       return self.fop.process_frame(
           lower_layer_response=response
       )

    # FOP-1 → Lower → ground
    def transmit_AD(self, frame):
        self.transmitted_frames.append(frame)
        frame_sequence_number = frame["N(S)"]
        fdu = frame["FDU"]
        tc_frame = tc_frame_generator(
            bypass_flag=0,
            CCF=0,
            frame_sequence_number=frame_sequence_number,
            data_field=fdu,
            Spacecraft_ID=1,
            VCID=self.fop.VCID
        )
        
        print(f"[Lower] Transmit AD | N(S): {frame['N(S)']}")
        print(f"[Lower] TC Frame | {tc_frame.hex()}")

        self.send_tc_callback(tc_frame)
        
        return tc_frame

    # FOP-1 → Lower → ground
    def transmit_BD(self, frame):
        fdu = frame["FDU"]
        tc_frame = tc_frame_generator(
            bypass_flag=1,
            CCF=0,
            frame_sequence_number=0,
            data_field=fdu,
            Spacecraft_ID=1,
            VCID=self.fop.VCID
        )

        print("[Lower] Transmit BD")
        print(f"[Lower] TC Frame | {tc_frame.hex()}")

        self.send_tc_callback(tc_frame)
        self.transmitted_frames.append(frame)
        
    # FOP-1 → Lower → ground
    def transmit_BC(self, frame):
        
        if frame["command"] == "Unlock":
            data_field = b"\x00"
        elif frame["command"] == "Set V(R)":
            data_field = b"\x82\x00" + frame["value"].to_bytes(1, "big")
        else:
            raise ValueError("[Error] Unknown BC command")
        
        tc_frame = tc_frame_generator(
            bypass_flag=1,
            CCF=1,
            frame_sequence_number=0,
            data_field=data_field,
            Spacecraft_ID=1,
            VCID=self.fop.VCID
        )

        print(f"[Lower] Transmit BC | {frame['command']}")
        print(f"[Lower] TC Frame | {tc_frame.hex()}")

        self.send_tc_callback(tc_frame)
        self.transmitted_frames.append(frame)


    # FOP-1 → Lower
    def abort(self, frame):
        self.abort_frames.append(frame)
        print("[abort] :", frame)