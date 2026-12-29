from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt


data_folder = Path("data/processed")

# Import both datasets
thorverton = pd.read_csv(
    data_folder / "45001_processed.csv",
    parse_dates=["date"]
)

pixton = pd.read_csv(
    data_folder / "45009_processed.csv",
    parse_dates=["date"]
)

# Create two subplots
fig, axes = plt.subplots(
    nrows=2,
    ncols=1,
    figsize=(14, 8),
    sharex=True
)

# Thorverton hydrograph
axes[0].plot(
    thorverton["date"],
    thorverton["flow_m3s_filled"],
    color="steelblue",
    linewidth=0.6
)

axes[0].set_title("(a) Exe at Thorverton – 45001")
axes[0].set_ylabel("Daily discharge (m³/s)")

# Pixton hydrograph
axes[1].plot(
    pixton["date"],
    pixton["flow_m3s_filled"],
    color="teal",
    linewidth=0.6
)

axes[1].set_title("(b) Exe at Pixton – 45009")
axes[1].set_ylabel("Daily discharge (m³/s)")
axes[1].set_xlabel("Year")

# Apply common formatting
for ax in axes:

    ax.set_yscale("log")
    ax.set_ylim(0.05, 400)

    # Display conventional decimal values
    ax.yaxis.set_major_formatter("{x:g}")

    # Grid lines
    ax.grid(True, which="major", alpha=0.3)
    ax.grid(True, which="minor", alpha=0.1)

    # Historical drought period
    ax.axvspan(
        pd.Timestamp("1975-01-01"),
        pd.Timestamp("1977-01-01"),
        color="orange",
        alpha=0.18,
        label="1975–1976 drought"
    )

    # Reservoir impoundment year
    ax.axvline(
        pd.Timestamp("1978-01-01"),
        color="darkred",
        linestyle="--",
        linewidth=1.2,
        label="Wimbleball impoundment (1978)"
    )

    ax.legend(loc="lower right", fontsize=9)

# Overall figure title
fig.suptitle(
    "Historical Daily River Flows – River Exe Catchment (Log Scale)"
)

# Add data source acknowledgement
fig.text(
    0.5,
    0.01,
    "Acknowledgement: Data from the UK National River Flow Archive",
    ha="center",
    fontsize=9,
    color="dimgray"
)

# Reserve space for the acknowledgement
fig.tight_layout(rect=[0, 0.04, 1, 1])



# Identify historical minimum and maximum flows

def flow_extremes(df, station_name):

    minimum = df.loc[df["flow_m3s"].idxmin()]
    maximum = df.loc[df["flow_m3s"].idxmax()]

    print(f"\n--- {station_name} ---")

    print("Minimum discharge:", minimum["flow_m3s"])
    print("Date of minimum:", minimum["date"].date())

    print("Maximum discharge:", maximum["flow_m3s"])
    print("Date of maximum:", maximum["date"].date())


flow_extremes(thorverton, "Thorverton")
flow_extremes(pixton, "Pixton")



# Define the figure directory
figure_folder = Path("figures")

figure_folder.mkdir(parents=True, exist_ok=True)

# Export the hydrograph
fig.savefig(
    figure_folder / "historical_daily_flows_log.png",
    dpi=300,
    bbox_inches="tight",
    facecolor="white"
)

print("Hydrograph saved successfully.")

plt.show()
