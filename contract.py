class StorageContract:
    def __init__(self):
        self.storage = ""

    def get_storage(self):
        return self.storage

    def update_storage(self, value):
        self.storage = value
        return self.storage
