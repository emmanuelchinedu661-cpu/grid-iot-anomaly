# noinspection PyTypeChecker
import pandas as pd
import numpy as np
from datetime import datetime, timedelta

def simulate_sensor_data(n_records: int = 2000, anomaly_fraction: float = 0.05) -> pd.DataFrame:
    """
    Simulates time-series sensor readings for an industrial machine.

    Parameters:
        n_records (int): Total number of sensor readings to generate.
        anomaly_fraction (float): proportion of readings that are anomalous.

    Returns:
        pd.DataFrame: DataFrame with timestamp and sensor columns.
    """
    np.random.seed(42)

    # Generate evenly spaced timestamps - one reading every 30 seconds
    start_time = datetime(2024, 1, 1, 6, 0, 0)
    timestamps = [start_time + timedelta(seconds=30 * i) for i in range(n_records)]

    # Normal sensor readings
    temperature = np.random.normal(loc=75.0, scale=3.0, size=n_records).tolist() # type: ignore
    vibration = np.random.normal(loc=0.5, scale=0.05, size=n_records).tolist() # type: ignore
    pressure = np.random.normal(loc=120.0, scale=5.0, size=n_records).tolist() # type: ignore

    #Inject anomalies at random indices
    n_anomalies = int(n_records * anomaly_fraction)
    anomaly_indices = np.random.choice(n_records, size=n_anomalies, replace=False) # type : ignore

    for idx in anomaly_indices.tolist():
        anomaly_type = np.random.choice(["high_temp", "high_vib", "low_pressure"]) # type: ignore
        if anomaly_type == "high_temp":
            temperature[idx] = float(np.random.uniform(110, 130))
        elif anomaly_type == "high_vib":
            vibration[idx] = float(np.random.uniform(1.5, 3.0))
        elif anomaly_type == "low_pressure":
            pressure[idx] = float(np.random.uniform(60, 80)) # type: ignore[attr-defined]

    data = {
        "timestamp":   timestamps,
        "temperature":   np.round(temperature, 2).tolist(), # type: ignore
        "vibration":    np.round(vibration, 4).tolist(), # type: ignore
        "pressure":    np.round(pressure, 2).tolist(), # type: ignore
    }

    df = pd.DataFrame(data)
    return df

if __name__ == "__main__":
    result_df = simulate_sensor_data()
    print(result_df.head(10)) # type: ignore
    print(f"\nTotal records: {len(result_df)}")
    print(f"Date range: {df.timestamp.min()} - {df.timestamp.max()}") # type: ignore
