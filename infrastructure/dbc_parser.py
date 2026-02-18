class DBCParser:

    def __init__(self):
        self.db = None


    def load(self, dbc_path):

        import cantools

        self.db = cantools.database.load_file(dbc_path)


    def decode_message(self, message_id, data):

        if self.db is None:
            raise Exception("DBC not loaded")

        try:
            decoded = self.db.decode_message(message_id, data)

            return decoded

        except Exception:
            return {}
