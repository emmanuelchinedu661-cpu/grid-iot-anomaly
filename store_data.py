# noinspection PyTypeChecker
import griddb_python as griddb
import pandas as pd
from simulate_data import simulate_sensor_data

def get_griddb_store():
    factory = griddb.StoreFactory.get_instance()
    store = factory.get_store(
        host="127.0.0.1",
        port=10001,
        cluster_name="defaultCluster",
        username="admin",
        password="admin"
    )
    return store

def create_container(store, container_name: str):
    container_info = griddb.ContainerInfo(
        name=container_name,
        column_info_list=[
            ["timestamp",   griddb.Type.TIMESTAMP],
            ["temperature",  griddb.Type.DOUBLE],
            ["vibration", griddb.Type.DOUBLE],
            ["pressure", griddb.Type.DOUBLE],
        ],
        type=griddb.ContainerType.TIME_SERIES,
        row_key=True
    )
    container = store.put_container(container_info)
    container.set_auto_commit(False)
    return container

def store_sensor_data(container, df: pd.DataFrame) -> None:
    for _, row in df.iterrows():
        container.put(
            row["timestamp"],
            [
                row["timestamp"],
                float(row["temperature"]),
                float(row["vibration"]),
                float(row["pressure"]),
            ]
        )
    container.commit()
    print(f"Successfully stored {len(df)} records in GridDB.")

if __name__ == "__main__":
    df = simulate_sensor_data()
    store = get_griddb_store()
    container = create_container(store, "machine_sensor_data")
    store_sensor_data(container, df)
