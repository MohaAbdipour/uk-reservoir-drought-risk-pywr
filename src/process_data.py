from pathlib import Path
from load_data import load_nrfa_data


def process_flows(df):

    df = df.copy()

    # Identify missing observations
    missing = df["flow_m3s"].isna()

    # Check that missing values are isolated
    isolated = (
        missing
        & df["flow_m3s"].shift(1).notna()
        & df["flow_m3s"].shift(-1).notna()
    )

    if (missing & ~isolated).any():
        raise ValueError("Non-isolated missing observations found.")

    # Record which observations are estimated
    df["is_imputed"] = missing

    # Fill isolated missing observations
    df["flow_m3s_filled"] = df["flow_m3s"].interpolate(
        method="linear",
        limit=1,
        limit_area="inside"
    )

    # Convert discharge to ML/day
    df["flow_mld"] = df["flow_m3s_filled"] * 86.4

    return df


if __name__ == "__main__":

    data_folder = Path("data/raw")

    thorverton = load_nrfa_data(data_folder / "45001_gdf.csv")
    pixton = load_nrfa_data(data_folder / "45009_gdf.csv")

    thorverton = process_flows(thorverton)
    pixton = process_flows(pixton)

    print("\nThorverton:")
    print(thorverton.head())

    print("\nPixton:")
    print(pixton.head())

    print("\nImputed Thorverton observation:")
    print(thorverton[thorverton["is_imputed"]])

        # Define the output directory
    output_folder = Path("data/processed")

    output_folder.mkdir(parents=True, exist_ok=True)

    # Export processed datasets
    thorverton.to_csv(
        output_folder / "45001_processed.csv",
        index=False
    )

    pixton.to_csv(
        output_folder / "45009_processed.csv",
        index=False
    )

    print("\nProcessed datasets saved successfully.")