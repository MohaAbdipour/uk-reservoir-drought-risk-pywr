from pathlib import Path
import pandas as pd


def load_nrfa_data(file_path):
    df = pd.read_csv(
        file_path,
        skiprows=20,
        header=None,
        names=["date", "flow_m3s", "quality_flag"],
        parse_dates=["date"]
    )

    return df


if __name__ == "__main__":

    data_folder = Path("data/raw")

    thorverton = load_nrfa_data(data_folder / "45001_gdf.csv")
    pixton = load_nrfa_data(data_folder / "45009_gdf.csv")

    print("Thorverton:")
    print(thorverton.shape)
    print(thorverton["quality_flag"].value_counts(dropna=False))

    print("\nPixton:")
    print(pixton.shape)
    print(pixton["quality_flag"].value_counts(dropna=False))