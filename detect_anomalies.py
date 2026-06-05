import pandas as pd
from sklearn.ensemble import IsolationForest
from sklearn.preprocessing import StandardScaler

def detect_anomalies(df: pd.DataFrame, contamination: float = 0.05) -> pd.DataFrame:
    """
    Applies Isolation Forest to detect anomalies in sensor data.

    Parameters:
        df (pd.DataFrame): Sensor DataFrame
        contamination (float): Expected proportion of anomalies.

    Returns:
        pd.DataFrame: Original DataFrame with added 'anomaly' boolean column.
    """

    features = ["temperature", "vibration", "pressure"]
    x = df[features].copy()

    scaler = StandardScaler()
    x_scaled = scaler.fit_transform(x)

    model = IsolationForest(
        n_estimators=100,
        contamination=contamination,
        random_state=42
    )
    model.fit(x_scaled)

    predictions = model.predict(x_scaled)
    result_df = df.copy()
    result_df["anomaly"] = predictions == -1

    n_anomalies = result_df["anomaly"].sum()
    print(f"Anomalies detected: {n_anomalies} out of {len(result_df)} records ({n_anomalies/len(result_df)*100:.1f}%)")

    return result_df

if __name__ == "__main__":
    from simulate_data import simulate_sensor_data
    df = simulate_sensor_data()
    result = detect_anomalies(df)
    print(result[result["anomaly"] == True].head(10))