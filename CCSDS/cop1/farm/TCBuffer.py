class TCBuffer:
    def __init__(self):
        self.data = None
        self.capacity = 1

    def is_available(self):
        return self.data is None

    def store(self, data_field):
        if not self.is_available():
            return False

        self.data = data_field
        return True

    def release(self):
        if self.data is None:
            return None

        data_field = self.data
        self.data = None
        return data_field
