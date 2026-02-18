import tkinter as tk
from tkinter import ttk
import pandas as pd
import plotly.graph_objects as go


class MainUI:

    def __init__(self, controller):

        self.controller = controller
        self.df = None

        self.root = tk.Tk()
        self.root.title("Fault Detection AI - Vehicle Health Monitor")
        self.root.geometry("420x300")

        # Title
        tk.Label(
            self.root,
            text="Vehicle Signal Analysis",
            font=("Arial", 14, "bold")
        ).pack(pady=10)

        # Signal dropdown label
        tk.Label(
            self.root,
            text="Select Signal:"
        ).pack()

        # Dropdown
        self.signal_dropdown = ttk.Combobox(
            self.root,
            state="readonly",
            width=30
        )
        self.signal_dropdown.pack(pady=5)

        # Load button
        tk.Button(
            self.root,
            text="Load Log",
            command=self.load_log,
            width=20
        ).pack(pady=5)

        # Run analysis button
        tk.Button(
            self.root,
            text="Run Analysis",
            command=self.run_analysis,
            width=20
        ).pack(pady=5)

        # Health score label
        self.health_label = tk.Label(
            self.root,
            text="Health Score: Not calculated",
            font=("Arial", 11, "bold")
        )
        self.health_label.pack(pady=5)

        # Vehicle status label
        self.status_label = tk.Label(
            self.root,
            text="Vehicle Status: Unknown",
            font=("Arial", 12, "bold")
        )
        self.status_label.pack(pady=5)

        # Auto load log
        self.load_log()


    def load_log(self):

        try:

            log_path = self.controller.config["paths"]["log"]

            print("Loading log from:", log_path)

            self.df = pd.read_csv(log_path)

            print("Columns:", self.df.columns.tolist())

            signals = self.df["signal"].unique().tolist()

            print("Signals:", signals)

            self.signal_dropdown["values"] = signals

            if signals:
                self.signal_dropdown.current(0)

            print("Log loaded successfully")

        except Exception as e:

            print("Error loading log:", e)


    def run_analysis(self):

        if self.df is None:

            print("No log loaded")
            return

        signal = self.signal_dropdown.get()

        if not signal:

            print("No signal selected")
            return

        df_signal = self.df[self.df["signal"] == signal]

        values = df_signal["value"]

        # Calculate anomaly (variation)
        std = values.std()
        anomaly = min(std / 100, 1)

        # Calculate drift
        drift = min(abs(values.iloc[-1] - values.iloc[0]) / 100, 1)

        # Threshold violation
        threshold = 0
        if values.max() > values.mean() + 2 * std:
            threshold = 0.2

        # Timeout detection
        timeout = 0
        if len(values) < 10:
            timeout = 0.2

        # Calculate health score
        health_score = self.controller.health_calculator.calculate(
            anomaly=anomaly,
            drift=drift,
            threshold=threshold,
            timeout=timeout
        )

        # Determine vehicle status
        if health_score >= 80:
            status = "HEALTHY"
        elif health_score >= 50:
            status = "WARNING"
        else:
            status = "FAULTY"

        # Update UI labels
        self.health_label.config(
            text=f"Health Score: {health_score}%"
        )

        self.status_label.config(
            text=f"Vehicle Status: {status}"
        )

        print("Health Score:", health_score)
        print("Vehicle Status:", status)

        # Plot graph
        fig = go.Figure()

        fig.add_trace(go.Scatter(
            x=df_signal["timestamp"],
            y=df_signal["value"],
            mode="lines",
            name=signal
        ))

        fig.update_layout(
            title=f"{signal} | Health Score: {health_score}% | Status: {status}",
            xaxis_title="Time",
            yaxis_title="Value"
        )

        fig.show()


    def run(self):

        self.root.mainloop()
