import pandas as pd


class LogReader:

    def read_raw(self, csv_path):

        df = pd.read_csv(csv_path)

        return df
