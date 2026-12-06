# Frame Size and Modulation

## 1. Objective

The objective was to validate the receiver using controlled IEEE 802.11 OFDM recordings with known frame counts and different modulation schemes, and to investigate synchronization failures observed during decoding.

## 2. Controlled Signal Generation

The `wifi_loopback.grc` flowgraph was modified to replace the periodic Message Strobe with a Controlled Frame Generator implemented as an Embedded Python Block. It sends a configurable number of application messages to the MAC block, with configurable payload size and message interval.

The recording is taken after packet padding and before channel impairments. The final controlled tests used 20 messages, a 1,500-byte application payload and a 20 MHz sample rate. The message interval was 500 ms; this is a wall-clock generation parameter, not the interframe separation in recorded samples.

The MAC implementation rejected an attempted 2,000-byte application payload. The tests therefore used 1,500 bytes. With the observed 24-byte MAC header and 4-byte FCS, the PSDU length was 1,528 bytes.

## 3. Modulation and Frame Duration

The number of OFDM data symbols is `ceil((16 + 8 × LENGTH + 6) / N_DBPS)`.

| Configuration | BPSK 1/2 | 64-QAM 3/4 |
|---|---:|---:|
| Encoding index | 0 | 7 |
| Data bits per symbol | 24 | 216 |
| Data symbols | 511 | 57 |
| PPDU samples (400 + 80 × symbols) | 41,280 | 4,960 |

## 4. Synchronization Improvement

The receiver uses autocorrelation with a 16-sample delay, a 48-sample summation window, a detection threshold of 0.8 and a minimum plateau of 16 samples.

The normalization uses the magnitude of the complex correlation divided by the geometric mean of the two window energies, with a small constant (1e-8) to avoid division by zero.

The original moving-average summation produced additional synchronization tags in some controlled runs. Changing its maximum iteration setting from 4,096 to 48 improved the LS result, but extra detections remained with LMS in a subsequent run. Both moving-average summations were therefore replaced by FIR filters with decimation 1 and 48 unit taps. This retains the intended rectangular-window sum without a recursive running-sum implementation.

![FIR-based synchronization chain](../../prints/frame_size_modulation/fir_synchronization.png)

*Figure 1 — Experimental FIR implementation with the previous moving-average blocks disabled.*

The observations are consistent with a numerical or implementation-related synchronization issue; they do not independently establish its precise root cause.

## 5. Recording Validation and Padding

The `check_preambles.py` script independently checks candidate preambles using normalized autocorrelation. The `add_padding.py` script appends zero-valued complex samples to allow downstream processing at the end of a finite recording. The padded files retain the original data.

The controlled recordings are reused in the equalizer and dynamic frame length experiments. Check the File Source paths before running on another computer. The scripts may require adjustment of their input paths.

## 6. Integration Status

The FIR-based synchronization chain was retained in the final ADALM-Pluto receiver. The controlled recordings and receiver are preserved separately for reproducible offline testing.

See [experimental results](RESULTS.md) and [screenshots](../../prints/frame_size_modulation/).
