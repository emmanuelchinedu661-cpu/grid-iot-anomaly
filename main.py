from simulate_data import simulate_sensor_data
from store_data import get_griddb_store, create_container, store_sensor_data
from query_data import query_sensor_data
from detect_anomalies import detect_anomalies
from visualize import visualize_anomalies

def run_pipeline():
    print("=" * 55)
    print(" GridDB IoT Anomaly Detection Pipeline")
    print("=" * 55)

    # Step 1: Simulate sensor data
    print("\n[1/4] Simulating sensor data...")
    df_raw = simulate_sensor_data(n_records=2000, anomaly_fraction=0.05)
    print(f"Generated {len(df_raw)} sensor records.")

    #Step 2: Sore in GridDB
    print("\n[2/4] Creating container and storing sensor data...")
    store = get_griddb_store()
    container = create_container(store, "machine_sensor_data")
    store_sensor_data(container, df_raw)

    #Step 3: Query back from GridDB
    print("\n[3/4] Querying sensor data...")
    df_queried = query_sensor_data("machine_sensor_data")

    # Step 4: Detect anomalies and visualize
    print("\n[4/4] Running anomaly detection and visualization...")
    df_result = detect_anomalies(df_queried, contamination=0.05)
    visualize_anomalies(df_result)

    print("\nPipeline complete.")

if __name__ == "__main__":
    run_pipeline()

