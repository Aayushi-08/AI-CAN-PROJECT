from application.signal_controller import SignalController

# fake config for testing
config = {
    "ai": {
        "contamination": 0.02,
        "health_weight_anomaly": 0.4,
        "health_weight_drift": 0.2,
        "health_weight_threshold": 0.2,
        "health_weight_timeout": 0.2,
        "expected_interval": 0.1
    }
}

controller = SignalController(config)

print("SignalController import SUCCESS")
