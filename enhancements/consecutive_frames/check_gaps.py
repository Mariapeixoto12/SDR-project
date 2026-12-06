import numpy as np
from pathlib import Path

folder = Path(__file__).parent

samp_rate = 20e6
delay = 16
nwin = 48
threshold = 0.8
min_plateau = 16

frame_length = 880

for gap in [50, 25, 16, 10, 5]:

    file = folder / f"64qam_gap_{gap}us_padded.bin"

    if not file.exists():
        print(f"\nFile not found: {file.name}")
        continue

    x = np.fromfile(file, dtype=np.complex64)

    a = x[delay:]
    b = x[:-delay]

    window = np.ones(nwin)

    P = np.convolve(a * np.conj(b), window, mode="valid")
    R1 = np.convolve(np.abs(a)**2, window, mode="valid")
    R2 = np.convolve(np.abs(b)**2, window, mode="valid")

    metric = np.abs(P) / (np.sqrt(R1 * R2) + 1e-8)

    above = metric > threshold

    edges = np.diff(
        np.concatenate(([0], above.astype(int), [0]))
    )

    starts = np.where(edges == 1)[0]
    ends = np.where(edges == -1)[0]

    detections = [
        start for start, end in zip(starts, ends)
        if end - start >= min_plateau
    ]

    print(f"\n===== NOMINAL GAP {gap} us =====")
    print(f"Total samples: {len(x)}")
    print(f"Candidate preambles: {len(detections)}")

    for i, start in enumerate(detections, 1):
        print(f"Frame {i}: sample {start}")

    spacing = np.diff(detections)

    if len(spacing) > 0:

        spacing_us = spacing / samp_rate * 1e6

        estimated_gap_us = (
            (spacing - frame_length) / samp_rate * 1e6
        )

        print("\nSpacing between detections (us):")
        print(spacing_us)

        print("\nEstimated gap between frames (us):")
        print(estimated_gap_us)

        print(f"\nMean spacing: {np.mean(spacing_us):.2f} us")
        print(f"Mean estimated gap: {np.mean(estimated_gap_us):.2f} us")
        print(f"Minimum estimated gap: {np.min(estimated_gap_us):.2f} us")
        print(f"Maximum estimated gap: {np.max(estimated_gap_us):.2f} us")