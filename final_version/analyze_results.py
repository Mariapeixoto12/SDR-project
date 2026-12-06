
import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime
from pathlib import Path
import argparse


# --------------------------------------------------
# 1. Select the CSV file
# --------------------------------------------------

base_dir = Path(__file__).resolve().parent
results_dir = base_dir / "results"

parser = argparse.ArgumentParser(
    description="Analyze Wi-Fi receiver experimental results"
)

parser.add_argument(
    "csv_file",
    nargs="?",
    help="CSV file to analyze"
)

args = parser.parse_args()

if args.csv_file:
    csv_file = Path(args.csv_file).resolve()

else:
    csv_files = list(
        results_dir.glob("receiver_*.csv")
    )

    if not csv_files:
        raise FileNotFoundError(
            "No receiver CSV files found."
        )

    def capture_time(file):
        # The receiver records the capture timestamp in the filename.
        timestamp = "_".join(file.stem.rsplit("_", 3)[-3:])
        try:
            return datetime.strptime(timestamp, "%Y%m%d_%H%M%S_%f")
        except ValueError:
            return datetime.fromtimestamp(file.stat().st_mtime)

    csv_file = max(csv_files, key=capture_time)

print(f"\nAnalyzing: {csv_file.name}")


# --------------------------------------------------
# 2. Read experimental data
# --------------------------------------------------

df = pd.read_csv(csv_file)

if df.empty:
    raise ValueError(
        "The CSV does not contain any received frames."
    )

required_columns = {
    "frame_number",
    "elapsed_time_s",
    "equalizer",
    "snr_db",
    "cfo_hz",
    "abs_cfo_hz",
    "modulation",
    "frame_type",
    "frame_subtype"
}

missing_columns = required_columns - set(df.columns)

if missing_columns:
    raise ValueError(
        f"Missing CSV columns: {missing_columns}"
    )

numeric_columns = [
    "frame_number",
    "elapsed_time_s",
    "snr_db",
    "cfo_hz",
    "abs_cfo_hz"
]

for column in numeric_columns:
    df[column] = pd.to_numeric(
        df[column],
        errors="coerce"
    )

df = df.sort_values("frame_number")


# --------------------------------------------------
# 3. Create output directory
# --------------------------------------------------

plots_dir = (
    results_dir / "plots" / csv_file.stem
)

plots_dir.mkdir(
    parents=True,
    exist_ok=True
)

equalizer = df["equalizer"].iloc[0]

plt.rcParams.update({
    "figure.figsize": (9, 5),
    "font.size": 11,
    "axes.grid": True,
    "grid.alpha": 0.3,
    "savefig.dpi": 300
})


def save_plot(filename):

    plt.tight_layout()

    plt.savefig(
        plots_dir / filename,
        bbox_inches="tight"
    )

    plt.close()

    print(f"Plot saved: {filename}")


# --------------------------------------------------
# 4. General receiver statistics
# --------------------------------------------------

total_frames = len(df)

last_frame_time = df["elapsed_time_s"].max()

mean_snr = df["snr_db"].mean()

mean_cfo = df["cfo_hz"].mean()

mean_abs_cfo = df["abs_cfo_hz"].mean()

modulation_counts = (
    df["modulation"].value_counts()
)

frame_type_counts = (
    df["frame_type"].value_counts()
)

subtype_counts = (
    df["frame_subtype"].value_counts()
)

print("\n===== RECEIVER STATISTICS =====")

print(f"Equalizer: {equalizer}")
print(f"Valid MAC frames: {total_frames}")
print(f"Time to last frame: {last_frame_time:.2f} s")

print(f"Mean SNR: {mean_snr:.2f} dB")
print(f"Mean CFO: {mean_cfo:.2f} Hz")
print(f"Mean Abs CFO: {mean_abs_cfo:.2f} Hz")

print("\nModulation distribution:")
print(modulation_counts)

print("\nMAC frame types:")
print(frame_type_counts)

print("\nMAC frame subtypes:")
print(subtype_counts)


# --------------------------------------------------
# 5. SNR evolution
# --------------------------------------------------

plt.figure()

plt.plot(
    df["elapsed_time_s"],
    df["snr_db"],
    marker="o",
    label="Estimated SNR"
)

plt.axhline(
    mean_snr,
    linestyle="--",
    label=f"Mean SNR = {mean_snr:.2f} dB"
)

plt.xlabel("Time (s)")
plt.ylabel("SNR (dB)")

plt.title(
    f"SNR Evolution - {equalizer} Equalizer"
)

plt.legend()

save_plot("snr_evolution.png")


# --------------------------------------------------
# 6. CFO evolution
# --------------------------------------------------

plt.figure()

plt.plot(
    df["elapsed_time_s"],
    df["cfo_hz"] / 1000,
    marker="o",
    label="Estimated CFO"
)

plt.axhline(
    0,
    linestyle="--",
    label="Zero frequency offset"
)

plt.xlabel("Time (s)")
plt.ylabel("Frequency Offset (kHz)")

plt.title(
    f"CFO Evolution - {equalizer} Equalizer"
)

plt.legend()

save_plot("cfo_evolution.png")


# --------------------------------------------------
# 7. Absolute CFO evolution
# --------------------------------------------------

plt.figure()

plt.plot(
    df["elapsed_time_s"],
    df["abs_cfo_hz"] / 1000,
    marker="o",
    label="Absolute CFO"
)

plt.axhline(
    mean_abs_cfo / 1000,
    linestyle="--",
    label="Mean Absolute CFO"
)

plt.xlabel("Time (s)")
plt.ylabel("Absolute Frequency Offset (kHz)")

plt.title(
    f"Absolute CFO - {equalizer} Equalizer"
)

plt.legend()

save_plot("absolute_cfo_evolution.png")


# --------------------------------------------------
# 8. Cumulative valid MAC frames
# --------------------------------------------------

plt.figure()

plt.step(
    [0] + df["elapsed_time_s"].tolist(),
    [0] + df["frame_number"].tolist(),
    where="post"
)

plt.xlabel("Time (s)")
plt.ylabel("Valid MAC Frames")

plt.title(
    f"Cumulative Valid Frames - {equalizer}"
)

save_plot("cumulative_frames.png")


# --------------------------------------------------
# 9. Modulation distribution
# --------------------------------------------------

modulations = [
    "BPSK",
    "QPSK",
    "16-QAM",
    "64-QAM",
    "Unknown"
]

counts = modulation_counts.reindex(
    modulations,
    fill_value=0
)

plt.figure()

bars = plt.bar(
    counts.index,
    counts.values
)

plt.bar_label(bars)

plt.xlabel("Modulation")
plt.ylabel("Valid MAC Frames")

plt.title(
    f"Modulation Distribution - {equalizer}"
)

save_plot("modulation_distribution.png")


# --------------------------------------------------
# 10. MAC frame type distribution
# --------------------------------------------------

frame_types = [
    "Management",
    "Control",
    "Data",
    "Extension",
    "Unknown"
]

counts = frame_type_counts.reindex(
    frame_types,
    fill_value=0
)

plt.figure()

bars = plt.bar(
    counts.index,
    counts.values
)

plt.bar_label(bars)

plt.xlabel("MAC Frame Type")
plt.ylabel("Valid MAC Frames")

plt.title(
    f"MAC Frame Type Distribution - {equalizer}"
)

save_plot("frame_type_distribution.png")


# --------------------------------------------------
# 11. MAC frame subtype distribution
# --------------------------------------------------

plt.figure()

bars = plt.barh(
    subtype_counts.index,
    subtype_counts.values
)

plt.bar_label(bars)

plt.xlabel("Valid MAC Frames")
plt.ylabel("MAC Frame Subtype")

plt.title(
    f"MAC Frame Subtypes - {equalizer}"
)

save_plot("frame_subtype_distribution.png")


# --------------------------------------------------
# 12. SNR distribution by modulation
# --------------------------------------------------

valid_snr = df.dropna(
    subset=["snr_db", "modulation"]
)

if not valid_snr.empty:

    plt.figure()

    valid_snr.boxplot(
        column="snr_db",
        by="modulation"
    )

    plt.suptitle("")

    plt.xlabel("Modulation")
    plt.ylabel("SNR (dB)")

    plt.title(
        f"SNR by Modulation - {equalizer}"
    )

    save_plot("snr_by_modulation.png")


# --------------------------------------------------
# 13. Save statistical summary
# --------------------------------------------------

summary = pd.DataFrame([{
    "equalizer": equalizer,
    "valid_frames": total_frames,
    "time_to_last_frame_s": last_frame_time,
    "mean_snr_db": mean_snr,
    "min_snr_db": df["snr_db"].min(),
    "max_snr_db": df["snr_db"].max(),
    "std_snr_db": df["snr_db"].std(),
    "mean_cfo_hz": mean_cfo,
    "mean_abs_cfo_hz": mean_abs_cfo,
    "std_cfo_hz": df["cfo_hz"].std()
}])

summary.to_csv(
    plots_dir / "summary.csv",
    index=False
)

print("\n===== ANALYSIS COMPLETE =====")
print(f"Results saved in: {plots_dir}")
