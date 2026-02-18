import numpy as np
from sklearn.ensemble import IsolationForest


class AnomalyDetector:

    def __init__(self, contamination):

        self.model = IsolationForest(
            contamination=contamination,
            random_state=42
        )


    def detect(self, values):

        values = np.array(values).reshape(-1, 1)

        preds = self.model.fit_predict(values)

        indices = np.where(preds == -1)[0]

        ratio = len(indices) / len(values)

        return ratio, indices.tolist()
