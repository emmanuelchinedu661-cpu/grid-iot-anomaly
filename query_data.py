import griddb_python as griddb
import pandas as pd
from store_data import get_griddb_store


def query_sensor_data(container_name: str = "machine_sensor_data") -> pd.DataFrame:
    """
    Queries all sensor records from a Grid DB Time Series Container.
    Parameters:
        container_name (str): Name of the Grid DB Container.

    Returns:
        pd.DataFrame: Dataframe containing all sensor readings.

    """
    store = get_griddb_store()
    container = store.get_container(container_name)

    if container is None:
        raise RuntimeError(f"Container '{container_name}' not found in GridDB.")

    query = container.query("SELECT * ORDER BY timestamp ASC")
    result_set = query.fetch()

    records = []
    while result_set.has_next():
        row = result_set.next()
        records.append({
            "timestamp":   row[0],
            "temperature": row[1],
            "vibration":   row[2],
            "pressure":    row[3]
        })
    df = pd.DataFrame(records)
    df["timestamp"] = pd.to_datetime(df["timestamp"])
    print(f"Retrieved {len(df)} records from GridDB.")
    return df

if __name__ == "__main__":
    result_df = query_sensor_data()
    print(result_df.describe())