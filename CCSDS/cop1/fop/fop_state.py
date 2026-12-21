# FOP-1 State Transition Table

class FOPStateMixin:

    def transition_state(self, event):

        old_state = self.State

        if event == "E2" or event == "E6":
            if self.State in ["S2", "S3"]:
                self.State = "S1"

        elif event == "E1":
            if self.State in ["S4", "S5"]:
                self.State = "S1"
            elif self.State in ["S2", "S3", "S6"]:
                self.State = "S6"

        elif event == "E3":
            if self.State in ["S1","S2","S3","S4", "S5"]:
                self.State = "S6"

        elif event == "E4":
            if self.State in ["S1","S2","S3","S4"]:
                self.State = "S6"

        elif event == "E5":
            if self.State in ["S2","S3"]:
                self.State = "S6"

        elif event == "E7":
            if self.State in ["S1","S2","S3"]:
                self.State = "S6"

        elif event == "E8":
            if self.State in ["S1","S2","S3"]:
                self.State = "S2"

        elif event == "E9":
            if self.State in ["S1","S2","S3"]:
                self.State = "S3"

        elif event == "E11":
            if self.State in ["S1", "S2"]:
                self.State = "S3"

        elif event == "E10" or event == "E8" or event == "E12":
            if self.State in ["S1", "S3"]:
                self.State = "S2"

        elif event == "E13":
            if self.State in ["S1","S2","S3","S4"]:
                self.State = "S6"

        elif event == "E14":
            if self.State in ["S1","S2","S3","S4"]:
                self.State = "S6"
        
        elif event == "E15":
            if self.State in ["S1","S2","S3","S4"]:
                self.State = "S6"

        elif event == "E16":
            if self.State in ["S4"]:
                self.State = "S6"

        elif event == "E17":
            if self.State in ["S1", "S2", "S3", "S4", "S5"]:
                self.State = "S6"

        elif event == "E18":
            if self.State in ["S1", "S2", "S3", "S4", "S5"]:
                self.State = "S6"
           
        elif event == "E29":
            if self.State in ["S1", "S2", "S3", "S4", "S5"]:
                self.State = "S6"

        elif event == "E23" or event == "E31":
            if self.State in ["S6"]:
                self.State = "S1"

        elif event == "E32":
            if self.State in ["S6"]:
                self.State = "S2"

        elif event == "E24" or event == "E34":
            if self.State in ["S6"]:
                self.State = "S4"

        elif event == "E25" or event == "E27":
            if self.State in ["S6"]:
                self.State = "S5"

        elif event == "E33":
            if self.State in ["S6"]:
                self.State = "S3"

        elif event == "E42":
            if self.State in ["S1","S2","S3","S4", "S5"]:
                self.State = "S6"

        elif event == "E44":
            if self.State in ["S1","S2","S3","S4", "S5"]:
                self.State = "S6"

        elif event == "E46":
            if self.State in ["S1","S2","S3","S4", "S5"]:
                self.State = "S6"

        elif event == "E103":
            if self.State in ["S1", "S2", "S2"]:
                self.State = "S3"

        elif event == "E101":
            if self.State in ["S1", "S2", "S3"]:
                self.State = "S6"

        elif event == "E102":
            if self.State in ["S1", "S2", "S3"]:
                self.State = "S6"

        elif event == "E104":
            if self.State in ["S4"]:
                self.State = "S6"
            