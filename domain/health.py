class HealthScoreCalculator:

    def __init__(self, weights):

        self.weights = weights


    def calculate(self, anomaly, drift, threshold, timeout):

        penalty = (
            anomaly * self.weights["anomaly"] +
            drift * self.weights["drift"] +
            threshold * self.weights["threshold"] +
            timeout * self.weights["timeout"]
        )

        health = max(0, 1 - penalty) * 100

        return round(health, 2)
