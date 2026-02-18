import pandas as pd
import numpy as np
import os

os.makedirs("data", exist_ok=True)

duration = 300  # 5 minutes
step = 0.1

timestamps = np.arange(0, duration, step)

signals = {
    "RPM": lambda t: 800 + 200*np.sin(t/5) + np.random.normal(0, 20),
    "TEMP": lambda t: 70 + 5*np.sin(t/20) + np.random.normal(0, 1),
    "VOLT": lambda t: 12 + 0.2*np.sin(t/10) + np.random.normal(0, 0.05),
    "SPEED": lambda t: 60 + 10*np.sin(t/15) + np.random.normal(0, 2),
    "CURRENT": lambda t: 20 + 5*np.sin(t/8) + np.random.normal(0, 1)
}

rows = []

for t in timestamps:

    for signal, func in signals.items():

        value = func(t)

        rows.append({
            "timestamp": t,
            "signal": signal,
            "value": value
        })

df = pd.DataFrame(rows)

df.to_csv("data/synthetic_log.csv", index=False)

print("Synthetic log generated successfully.")
