import numpy as np
from pathlib import Path

# Load recorded OFDM signal
file_path = r"C:\Users\Maria\Desktop\MESTRADO\SDR\melhoramentos\frame_size_modulation\bpsk_1500bytes.bin"
x = np.fromfile(file_path, dtype=np.complex64)

samp_rate = 20e6
delay = 16
nwin = 48
threshold = 0.8
min_plateau = 16

# Normalized autocorrelation
a = x[delay:]
b = x[:-delay]

window = np.ones(nwin)

P = np.convolve(a * np.conj(b), window, mode="valid")
R1 = np.convolve(np.abs(a)**2, window, mode="valid")
R2 = np.convolve(np.abs(b)**2, window, mode="valid")

metric = np.abs(P) / (np.sqrt(R1 * R2) + 1e-8)

# Detect consecutive samples above threshold
above = metric > threshold

edges = np.diff(
    np.concatenate(([0], above.astype(int), [0]))
)

starts = np.where(edges == 1)[0]
ends = np.where(edges == -1)[0]

detections = []

for start, end in zip(starts, ends):

    if end - start >= min_plateau:
        detections.append((start, end))

print("\n===== PREAMBLE ANALYSIS =====")
print(f"Total samples: {len(x)}")
print(f"Candidate preambles: {len(detections)}")

for i, (start, end) in enumerate(detections, 1):

    print(
        f"Detection {i}: "
        f"sample {start}, "
        f"plateau {end-start} samples, "
        f"time {start/samp_rate*1e6:.2f} us"
    )