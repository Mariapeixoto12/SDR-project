import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path
import csv

folder = Path(__file__).parent
results = folder / "results"
results.mkdir(exist_ok=True)

# Experimental results
gaps = np.array([5.05, 10.05, 16.05, 37.55, 50.05])

pdr_original = [5, 5, 100, 100, 100]
pdr_optimized = [5, 100, 100, 100, 100]

# Save experimental results
with open(results / "consecutive_frames_pdr.csv", "w", newline="") as f:
    writer = csv.writer(f)

    writer.writerow([
        "Gap_us",
        "PDR_320",
        "PDR_240"
    ])

    writer.writerows(
        zip(gaps, pdr_original, pdr_optimized)
    )

# PDR comparison
plt.figure(figsize=(10, 6))

plt.plot(
    gaps, pdr_original,
    marker="o",
    linewidth=2,
    label="Original - 320 samples"
)

plt.plot(
    gaps, pdr_optimized,
    marker="s",
    linewidth=2,
    label="Optimized - 240 samples"
)

plt.xlabel("Interframe gap (us)")
plt.ylabel("Packet Delivery Ratio (%)")
plt.title("PDR vs Interframe Gap")
plt.ylim(-5, 105)
plt.xticks(gaps)
plt.grid(True, alpha=0.3)
plt.legend()
plt.tight_layout()

plt.savefig(
    results / "pdr_vs_interframe_gap.png",
    dpi=300
)

plt.close()

# Sync length comparison at 5.05 us
sync_lengths = ["320", "240", "200", "160"]
pdr = [5, 5, 5, 0]

plt.figure(figsize=(8, 5))

plt.bar(sync_lengths, pdr)

plt.xlabel("Synchronization length / delay (samples)")
plt.ylabel("Packet Delivery Ratio (%)")
plt.title("Synchronization Length at 5.05 us")
plt.ylim(0, 100)
plt.grid(axis="y", alpha=0.3)
plt.tight_layout()

plt.savefig(
    results / "sync_length_comparison.png",
    dpi=300
)

plt.close()

print("Results and plots saved successfully.")