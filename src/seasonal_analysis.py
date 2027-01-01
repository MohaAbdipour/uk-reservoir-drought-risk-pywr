import matplotlib.pyplot as plt

from pathlib import Path

import pandas as pd

from flow_statistics import flow_statistics




def load_observed_flow(station_id):
    """Load observed daily discharge for a gauging station."""

    data_folder = Path("data/processed")

    df = pd.read_csv(
        data_folder / f"{station_id}_processed.csv",
        parse_dates=["date"],
        index_col="date"
    )

    return df["flow_m3s"]


if __name__ == "__main__":

    # Load observed river flows
    common_flows = pd.DataFrame({
        "Thorverton": load_observed_flow("45001"),
        "Pixton": load_observed_flow("45009")
    })

    # Select the common analysis period
    common_flows = common_flows.sort_index()
    common_flows = common_flows.loc["1966-10-01":"2025-09-30"]

    # Retain paired observations
    common_flows = common_flows.dropna()

    # Check the dataset
    print(common_flows.head())
    print(common_flows.tail())
    print("\nPaired observations:", len(common_flows))

    # Count observations for each calendar month
    monthly_counts = common_flows.groupby(
        common_flows.index.month
    ).size()

    print("\nNumber of observations per month:")
    print(monthly_counts)

    # Calculate monthly hydrological statistics
    monthly_stats = {}

    for station in common_flows.columns:

        flow = common_flows[station]

        # Group daily observations by calendar month
        grouped = flow.groupby(flow.index.month)

        # Apply the existing statistical function
        stats = grouped.apply(flow_statistics).unstack()

        # Select relevant hydrological indicators
        stats = stats[["Mean", "Q5", "Q50", "Q95", "CV (%)"]]

        # Calculate skewness of daily discharge
        stats["Skewness"] = grouped.skew()

        stats.index.name = "Month"

        # Store results for subsequent analysis
        monthly_stats[station] = stats

        print(f"\n{station} (m³/s, except CV and skewness)")
        print(stats.round(3))
        

    # Define calendar months
    months = [
        "Jan", "Feb", "Mar", "Apr", "May", "Jun",
        "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"
    ]

    # Define station colours
    colours = {
        "Thorverton": "steelblue",
        "Pixton": "teal"
    }

    # Calculate overall Q95 from daily observations
    overall_q95 = common_flows.quantile(0.05)

    # Create the figure
    fig, axes = plt.subplots(
        2, 1,
        figsize=(10, 6.5),
        sharex=True
    )

    fig.suptitle(
        "River Exe – Monthly Q95\n"
        "October 1966 – September 2025",
        fontsize=14
    )

    # Plot seasonal low flows
    for ax, station in zip(axes, colours):

        q95 = monthly_stats[station]["Q95"]
        reference = overall_q95[station]

        ax.plot(
            q95.index,
            q95,
            marker="o",
            color=colours[station],
            linewidth=2,
            label="Monthly Q95"
        )

        # Add overall Q95 reference
        ax.axhline(
            reference,
            color="darkred",
            linestyle="--",
            linewidth=1.3,
            label=f"Overall Q95 ({reference:.3f} m³/s)"
        )

        ax.set_title(station, loc="left")
        ax.set_ylabel("Discharge (m³/s)")
        ax.set_ylim(bottom=0)

        ax.grid(axis="y", alpha=0.25)
        ax.legend(loc="upper center", frameon=False)

    axes[1].set_xticks(range(1, 13), months)

    # NRFA acknowledgement
    fig.text(
        0.5,
        0.015,
        "Acknowledgement: Data from the UK National River Flow Archive",
        ha="center",
        fontsize=9,
        color="dimgray"
    )

    fig.tight_layout(rect=[0, 0.04, 1, 1])

    # Export figure
    output = Path("figures/seasonal_q95.png")

    output.parent.mkdir(parents=True, exist_ok=True)

    fig.savefig(
        output,
        dpi=300,
        bbox_inches="tight",
        facecolor="white"
    )

    print("\nSeasonal Q95 figure saved successfully.")



    # Seasonal distribution of daily river flows
    fig2, axes2 = plt.subplots(
        2, 1,
        figsize=(10, 7),
        sharex=True,
        sharey=True
    )

    fig2.suptitle(
        "River Exe – Seasonal Distribution of Daily Flows\n"
        "October 1966 – September 2025",
        fontsize=14
    )

    for ax, station in zip(axes2, colours):

        stats = monthly_stats[station]
        colour = colours[station]

        # Central 90% of observed daily flows
        ax.fill_between(
            stats.index,
            stats["Q95"],
            stats["Q5"],
            color=colour,
            alpha=0.18,
            label="Q95 to Q5"
        )

        # Low flows
        ax.plot(
            stats.index,
            stats["Q95"],
            marker="v",
            color=colour,
            linewidth=1,
            label="Q95"
        )

        # Median flows
        ax.plot(
            stats.index,
            stats["Q50"],
            marker="o",
            color=colour,
            label="Median"
        )

        # Mean flows
        ax.plot(
            stats.index,
            stats["Mean"],
            linestyle="--",
            color="black",
            label="Mean"
        )

        # Format axes
        ax.set_title(station, loc="left")
        ax.set_ylabel("Daily discharge (m³/s)")

        ax.set_yscale("log")
        ax.set_ylim(0.35, 130)
        ax.set_yticks([0.5, 1, 2, 5, 10, 20, 50, 100])
        ax.yaxis.set_major_formatter("{x:g}")

        ax.grid(axis="y", alpha=0.2)

        ax.legend(
            loc="upper center",
            ncol=4,
            frameon=False
        )

    axes2[1].set_xticks(range(1, 13), months)

    # NRFA acknowledgement
    fig2.text(
        0.5,
        0.015,
        "Acknowledgement: Data from the UK National River Flow Archive",
        ha="center",
        fontsize=9,
        color="dimgray"
    )

    fig2.tight_layout(rect=[0, 0.04, 1, 1])

    # Export figure
    fig2.savefig(
        "figures/seasonal_flow_distribution.png",
        dpi=300,
        bbox_inches="tight",
        facecolor="white"
    )

    print("\nSeasonal flow distribution figure saved successfully.")





    plt.show()