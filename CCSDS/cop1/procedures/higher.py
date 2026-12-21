class HigherProcedures:

    def __init__(self, fop):
        self.fop = fop
        self.confirmations = []

    # Higher → FOP-1
    def send_fdu(self, fdu, service_type="AD"):

        print(f"[Higher] Transfer Request | {service_type} | FDU: {fdu.hex()}")

        return self.fop.process_frame( # Direct Method Call
            transfer_request={
                "service_type": service_type,
                "fdu": fdu}
        )

    # FOP-1 → Higher
    def positive_confirm(self, frame):
        fdu = frame["FDU"]
        self.confirmations.append(("positive", fdu))
        print(f"[Higher] Positive Confirm | {fdu.hex()}")

    # FOP-1 → Higher
    def accept_FDU(self, fdu):
        self.confirmations.append(("accept_FDU", fdu))
        print(f"[Higher] FDU Accepted | {fdu.hex()}")

    # FOP-1 → Higher
    def negative_confirm(self, frame):
        fdu = frame["FDU"]
        self.confirmations.append(("negative", fdu))
        print("[Higher] Negative Confirm:", fdu)

    # FOP-1 → Higher
    def reject_FDU(self, fdu):
        self.confirmations.append(("reject_FDU", fdu))
        print("[Higher] Reject FDU:", fdu)