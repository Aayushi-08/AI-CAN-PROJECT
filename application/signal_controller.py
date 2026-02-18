from domain.statistics import StatisticsService
from domain.anomaly import AnomalyDetector
from domain.health import HealthScoreCalculator


class SignalController:

    def __init__(self, config):

        self.config = config

        self.stats_service = StatisticsService()

        self.anomaly_detector = AnomalyDetector(
            config["ai"]["contamination"]
        )

        self.health_calculator = HealthScoreCalculator({
            "anomaly": config["ai"]["health_weight_anomaly"],
            "drift": config["ai"]["health_weight_drift"],
            "threshold": config["ai"]["health_weight_threshold"],
            "timeout": config["ai"]["health_weight_timeout"]
        })


    def analyze(self, df, lower, upper):

        stats = self.stats_service.compute(df)

        anomaly_ratio, anomaly_indices = \
            self.anomaly_detector.detect(df["value"].values)

        threshold_indices = df[
            (df["value"] < lower) |
            (df["value"] > upper)
        ].index.tolist()

        threshold_ratio = len(threshold_indices) / len(df)

        drift_value = abs(
            df["value"].iloc[-1] -
            df["value"].iloc[0]
        )

        drift_ratio = drift_value / max(abs(df["value"].mean()), 1)

        expected_interval = self.config["ai"]["expected_interval"]

        time_diff = df["timestamp"].diff()

        timeout_indices = df[
            time_diff > expected_interval * 2
        ].index.tolist()

        timeout_ratio = len(timeout_indices) / len(df)

        health_score = self.health_calculator.calculate(
            anomaly_ratio,
            drift_ratio,
            threshold_ratio,
            timeout_ratio
        )

        return {

            "stats": stats,

            "health": health_score,

            "anomaly_indices": anomaly_indices,

            "threshold_indices": threshold_indices,

            "timeout_indices": timeout_indices,

            "anomaly_ratio": anomaly_ratio,

            "threshold_ratio": threshold_ratio,

            "timeout_ratio": timeout_ratio

        }
