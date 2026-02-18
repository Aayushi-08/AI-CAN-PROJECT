import pandas as pd


class DecoderService:

    def __init__(self, dbc_parser):

        self.dbc_parser = dbc_parser


    def decode_log(self, raw_df):

        rows = []

        for _, row in raw_df.iterrows():

            msg_id = int(row["message_id"])

            data_bytes = bytes.fromhex(row["data"])

            decoded = self.dbc_parser.decode_message(
                msg_id,
                data_bytes
            )

            for signal, value in decoded.items():

                rows.append({
                    "timestamp": row["timestamp"],
                    "signal": signal,
                    "value": value
                })

        return pd.DataFrame(rows)
