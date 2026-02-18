class StatisticsService:

    def __init__(self):
        pass

    def compute(self, df):

        return {

            "mean": float(df["value"].mean()),

            "std": float(df["value"].std()),

            "min": float(df["value"].min()),

            "max": float(df["value"].max())

        }

