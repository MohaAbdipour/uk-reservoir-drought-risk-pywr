from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


def flow_statistics(flow):
    """Calculate descriptive statistics and flow exceedance values."""

    flow = flow.dropna()

    statistics = {
        "Mean": flow.mean(),
        "Standard deviation": flow.std(),
        "Minimum": flow.min(),
        "Maximum": flow.max(),
        "Q5": flow.quantile(0.95),
        "Q10": flow.quantile(0.90),
        "Q50": flow.quantile(0.50),
        "Q90": flow.quantile(0.10),
        "Q95": flow.quantile(0.05),
        "Q99": flow.quantile(0.01),
        "CV (%)": (flow.std() / flow.mean()) * 100
    }

    return pd.Series(statistics)


def plot_flow_duration(common_flows, title, ylabel, filename):

    """Plot and export flow duration curves for two gauging stations."""

    # Define exceedance probabilities
    exceedance = np.arange(1, 1000) / 10

    # Calculate corresponding discharge quantiles
    quantiles = (100 - exceedance) / 100

    fdc = common_flows.quantile(quantiles)
    fdc.index = exceedance

    # Create the figure
    fig, ax = plt.subplots(figsize=(11, 6))

    colours = {
        "Thorverton": "steelblue",
        "Pixton": "teal"
    }

    # Plot flow duration curves
    for station in common_flows.columns:

        ax.plot(
            fdc.index,
            fdc[station],
            color=colours[station],
            linewidth=1.8,
            label=station
        )

        # Highlight Q95
        ax.scatter(
            95,
            fdc.loc[95, station],
            color=colours[station],
            s=45,
            zorder=5
        )

    # Add Q95 reference line
    ax.axvline(
        95,
        color="darkred",
        linestyle="--",
        linewidth=1,
        label="95% exceedance"
    )

    # Format axes
    ax.set_yscale("log")
    ax.set_xlim(0, 100)
    ax.set_xticks(np.arange(0, 101, 10))
    ax.yaxis.set_major_formatter("{x:g}")

    ax.set_xlabel("Exceedance probability (%)")
    ax.set_ylabel(ylabel)

    ax.set_title(
        f"{title}\nOctober 1966 – September 2025"
    )


    ax.grid(True, which="major", alpha=0.3)
    ax.grid(True, which="minor", alpha=0.1)
    ax.legend()

    # NRFA acknowledgement
    fig.text(
        0.5,
        0.01,
        "Acknowledgement: Data from the UK National River Flow Archive",
        ha="center",
        fontsize=9,
        color="dimgray"
    )

    fig.tight_layout(rect=[0, 0.04, 1, 1])

    # Export figure
    figure_folder = Path("figures")
    figure_folder.mkdir(parents=True, exist_ok=True)

    fig.savefig(
        figure_folder / filename,
        dpi=300,
        bbox_inches="tight",
        facecolor="white"
    )

    plt.show()


if __name__ == "__main__":

    data_folder = Path("data/processed")

    thorverton = pd.read_csv(
        data_folder / "45001_processed.csv",
        parse_dates=["date"]
    )

    pixton = pd.read_csv(
        data_folder / "45009_processed.csv",
        parse_dates=["date"]
    )

    results = pd.DataFrame({
        "Thorverton": flow_statistics(thorverton["flow_m3s"]),
        "Pixton": flow_statistics(pixton["flow_m3s"])
    })

    print("\nHydrological Statistics (m³/s, except CV)")
    print(results.round(3))


    # Define the common analysis period
    start_date = "1966-10-01"
    end_date = "2025-09-30"

    # Align observed discharge by date
    common_flows = pd.DataFrame({
        "Thorverton": thorverton.set_index("date")["flow_m3s"],
        "Pixton": pixton.set_index("date")["flow_m3s"]
    })

    # Select the common period
    common_flows = common_flows.loc[start_date:end_date]

    # Retain dates with observations at both stations
    common_flows = common_flows.dropna()

    # Calculate statistics for the common period
    common_results = common_flows.apply(flow_statistics)

    print("\nCommon period statistics (1966–2025)")
    print("Paired observations:", len(common_flows))
    print(common_results.round(3))

    # Plot original flow duration curves
    plot_flow_duration(
        common_flows,
        title="Flow Duration Curves – River Exe Catchment",
        ylabel="Daily discharge (m³/s)",
        filename="flow_duration_curves.png"
    )

    # Define catchment areas in km²
    catchment_areas = pd.Series({
        "Thorverton": 600.9,
        "Pixton": 159.7
    })

    # Calculate specific discharge in L/s/km²
    specific_flows = common_flows.mul(1000).div(
        catchment_areas,
        axis="columns"
    )

    # Calculate specific discharge statistics
    specific_results = specific_flows.apply(flow_statistics)

    print("\nSpecific discharge statistics (L/s/km², except CV)")
    print(specific_results.round(3))

    # Plot normalised flow duration curves
    plot_flow_duration(
        specific_flows,
        title="Normalised Flow Duration Curves – River Exe Catchment",
        ylabel="Specific discharge (L/s/km²)",
        filename="normalised_flow_duration_curves.png"
    )