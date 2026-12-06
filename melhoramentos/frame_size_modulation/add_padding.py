import numpy as np
from pathlib import Path

folder = Path(__file__).parent

input_file = folder / "64qam_1500bytes.bin"
output_file = folder / "64qam_1500bytes_padded.bin"

# Load original signal
signal = np.fromfile(input_file, dtype=np.complex64)

# Add 2000 zero samples at the end
padding = np.zeros(2000, dtype=np.complex64)

output = np.concatenate((signal, padding))

output.tofile(output_file)

print(f"Original samples: {len(signal)}")
print(f"Added samples: {len(padding)}")
print(f"Final samples: {len(output)}")
print(f"Saved to: {output_file}")