class Management:

    def __init__(self, fop):
        self.fop = fop
        self.confirmations = []
        self.alerts = []
        self.rejections = []

    # Management → FOP
    def send_directive(self, directive):
        print(f"[Management] Directive | {directive}")
        return self.fop.process_frame(directive=directive)

    # FOP → Management
    def confirm(self, message):
        self.confirmations.append(message)
        print(f"[Management] Confirm | {message}")

    # FOP → Management
    def alert(self, message):
        self.alerts.append(message)
        print("[Management] Alert:", message)

    # FOP → Management
    def reject(self, payload):
        self.rejections.append(payload)
        print("[Management] Reject:", payload)