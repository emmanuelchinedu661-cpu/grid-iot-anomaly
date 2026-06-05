import pandas as pd
import plotly.graph_objs as go
from plotly.subplots import make_subplots

def visualize_anomalies(df: pd.DataFrame) -> None:
    """
    Creates an interactive plotly chart showing sensor readings and anomalies.

    Parameters:
        df (pd.DataFrame): Sensor DataFrame with 'anomaly' boolean column.
    """

    normal  = df[df["anomaly"] == False]
    anomalies = df[df["anomaly"] == True]

    sensors = {
        "temperature":  {"label": "Temperature (℉)", "color": "#1f77b4", "row": 1},
        "vibration":    {"label": "Vibration (mm/s)", "color": "#2ca02c", "row": 2},
        "pressure":     {"label": "Pressure (PSI)", "color": "#ff7f0e", "row": 3}
    }

    fig = make_subplots(
        rows=3, cols=1,
        shared_xaxes=True,
        subplot_titles=[s["label"] for s in sensors.values()],
        vertical_spacing=0.08
    )

    for sensor, config in sensors.items():
        row = config["row"]

        fig.add_trace(
            go.Scatter(
                x=normal["timestamp"],
                y=normal[sensor],
                mode="lines",
                name=f"{config['label']} - Normal",
                line=dict(color=config["color"], width=1),
                opacity=0.7,
            ),
            row=row, col=1
        )

        fig.add_trace(
            go.Scatter(
                x=anomalies["timestamp"],
                y=anomalies[sensor],
                mode="markers",
                name=f"{config['label']} - Anomaly",
                marker=dict(color="red", size=7, symbol="x")
            ),
            row=row, col=1
        )

    fig.update_layout(
        title=dict(
            text="Industrial IoT Sensor Anomaly Detection - Factory Floor Machine",
            font=dict(size=18)
        ),
        height=800,
        template="plotly_dark",
        legend=dict(orientation="h", y=-0.05),
        hovermode="x unified"
    )

    fig.update_xaxes(title_text="Timestamp", row=3, col=1)
    fig.show()
    fig.write_html("anomaly_dashboard.html")
    print("Dashboard saved to anomaly_dashboard.html")

if __name__ == "__main__":
    from simulate_data import simulate_sensor_data
    from detect_anomalies import detect_anomalies
    df = simulate_sensor_data()
    result_df = detect_anomalies(df)
    visualize_anomalies(result_df)