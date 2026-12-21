# FOP-1 Alert handling

class FOPAlertMixin:   
    #temp
        def alert(self, reason):
            # Validate the Alert Reason Code.
            if reason not in [
                "synch", "CLCW", "limit",
                "NN(R)", "Lockout", "T1",
                "term", "LLIF"
            ]:
                print("Invalid Alert Reason")
                return

            # 1. Cancel Timer.
            self.timer_active = False

            # 2. Purge Sent Queue.
            self.purge_sent_queue()

            # 3. Purge Wait Queue.
            self.Wait_Queue[0] = None

            # 4. Negative Confirm for pending Initiate AD Service Directive.
            notifications = []

            if self.pending_initiate_ad_directive:
                notifications.append((
                    "directive_confirm",
                    {
                        "[directive]": "Initiate AD Service",
                        "[result]": "negative"
                    }
                ))
                self.pending_initiate_ad_directive = False

            notifications.append(("management_alert", reason))

            self.dispatch_actions(notifications)