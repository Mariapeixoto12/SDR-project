# Final Version — IEEE 802.11 OFDM Receiver

## Overview

This directory contains the final ADALM-Pluto receiver developed throughout the project. It receives complex baseband samples and decodes IEEE 802.11 OFDM MAC frames, while providing runtime equalizer selection and experimental statistics.

## Files

- `week8_final_pluto.grc`: main GNU Radio Companion flowgraph.
- `week8_final_pluto.py`: generated Python flowgraph.
- `week8_final_pluto_epy_block_0.py`: generated MAC frame counter module.
- `analyze_results.py`: post-processing script.
- `results/`: per-execution CSV data and generated plots.
- [RESULTS.md](RESULTS.md): preliminary over-the-air validation.

## Receiver architecture

ADALM-Pluto Source → short-preamble detection and coarse CFO correction → long-preamble synchronization → 64-point FFT → frame equalization and SIGNAL decoding → MAC decoding → frame counter and CSV export.

The short-preamble detector uses a lag of 16 samples and a correlation window of 48 samples. The correlation and power sums are implemented using FIR filters with unity coefficients and decimation 1. The correlation magnitude is normalized by the geometric mean of the two window energies, with a small constant (1e-8) added to the denominator.

The final implementation retains the original WiFi Sync Short block. The experimental adaptive forwarding limit is documented separately and is not included in this receiver.

## Configuration

| Parameter | Value in the reviewed flowgraph |
|---|---|
| Sample rate | 20 MS/s |
| RF center frequency | 2.412 GHz (channel 1) |
| RF bandwidth | 20 MHz |
| Pluto buffer size | 262,144 |
| Gain mode | Slow attack |
| Correlation window | 48 samples |
| Detection threshold | 0.8 |
| Minimum plateau | 16 samples |
| Sync Long length / input delay | 320 samples |
| Initial equalizer | STA |
| Statistics reporting interval | 5 s |

LS, LMS, COMB and STA can be selected using the graphical interface. STA is the initial setting, not a proven universally optimal algorithm. The optional time-domain correlation display is disabled by default to reduce visualization overhead.

## Running the receiver

Requirements: GNU Radio with Qt GUI, gr-ieee802-11, Pluto IIO support and a connected ADALM-Pluto. The analysis script also requires NumPy/pandas/Matplotlib as applicable.

1. Connect the Pluto and its receive antenna. In an environment with libiio tools, run `iio_info -s` to identify the current device URI.
2. Open `final_version/week8_final_pluto.grc` in GNU Radio Companion.
3. Set the Pluto URI to the detected device. The USB URI may change after reconnection.
4. Configure the center frequency in both the Pluto Source and the WiFi Frame Equalizer to match the desired 20 MHz channel.
5. Save the flowgraph and generate the Python files (F5). Run it (F6).
6. Select the desired equalizer. Stop the receiver normally to close the CSV file and print final statistics.

The MAC Frame Counter saves its CSV files in a `results` directory relative to the generated module. Switching equalizers closes the current CSV and starts a new statistics session. Frames in flight around a switch may be attributed to the wrong session; independent runs are preferable for quantitative comparisons.

From the project root, run the analysis script in the appropriate Python environment:

```powershell
python final_version/analyze_results.py
```

To analyze a specific recording, pass its CSV path as an argument. The script is intended to produce plots of SNR, CFO, cumulative frame counts, modulation and frame types.

## Development and experimental evidence

- [Frame generation and synchronization](../melhoramentos/frame_size_modulation/FRAME_SIZE_MODULATION.md)
- [Equalizer analysis](../melhoramentos/equalizer_analysis/EQUALIZER_ANALYSIS.md)
- [Dynamic frame experiment](../melhoramentos/dynamic_frame/DYNAMIC_FRAME.md)
- [Interactive receiver](../melhoramentos/interactive_receiver/INTERACTIVE_RECEIVER.md)
- [Final receiver results](RESULTS.md)

## Limitations

The Pluto receiver has decoded real Wi-Fi traffic, but overflow indications were still observed. Continuous loss-free operation at 20 MS/s has not been demonstrated. The number of transmitted frames is unknown during passive reception, so decoded frame counts alone cannot determine PDR. The current final implementation must be validated again after the repository reorganization.
