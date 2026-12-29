from pathlib import Path
import pandas as pd
from load_data import load_nrfa_data


def validate_data(df, station_name, start_date, end_date):

    print(f"\n--- {station_name} ---")

    dates = pd.to_datetime(df["date"], errors="coerce")

    expected_dates = pd.date_range(
        start=start_date,
        end=end_date,
        freq="D"
    )

    missing_dates = expected_dates.difference(dates)
    unexpected_dates = pd.DatetimeIndex(
        dates.dropna()
    ).difference(expected_dates)

    print("Total records:", len(df))
    print("Expected records:", len(expected_dates))
    print("Invalid dates:", dates.isna().sum())
    print("Duplicate dates:", dates.dropna().duplicated().sum())
    print("Missing dates:", len(missing_dates))
    print("Unexpected dates:", len(unexpected_dates))
    print("Chronological order:", dates.is_monotonic_increasing)
    print("Missing flow values:", df["flow_m3s"].isna().sum())
    print("Negative flows:", (df["flow_m3s"] < 0).sum())
    print("Minimum flow:", df["flow_m3s"].min())
    print("Maximum flow:", df["flow_m3s"].max())


if __name__ == "__main__":

    data_folder = Path("data/raw")

    thorverton = load_nrfa_data(data_folder / "45001_gdf.csv")
    pixton = load_nrfa_data(data_folder / "45009_gdf.csv")

    validate_data(thorverton, "Thorverton", "1956-04-30", "2025-09-30")
    validate_data(pixton, "Pixton", "1966-04-28", "2025-09-30")

    comparison = thorverton.merge(
        pixton,
        on="date",
        suffixes=("_thorverton", "_pixton"),
        how="inner"
    )

    period = comparison[
        comparison["date"].between(
            "2024-09-25",
            "2024-10-06"
        )
    ]

    print("\nFlow comparison around the missing observation:")

    print(period[
        ["date", "flow_m3s_thorverton", "flow_m3s_pixton"]
    ].to_string(index=False))