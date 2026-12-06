# Equalizer Analysis — Experimental Results

## 1. Preliminary BPSK experiments

| Condition | LS | LMS | COMB | STA |
|---|---:|---:|---:|---:|
| Reference, no additional impairments | 16 | 15 | 16 | 16 |
| Multipath, taps [1, 0, 0.5], noise voltage 0.1 | 23 | 23 | 23 | 23 |
| Rayleigh fading, 1000 Hz, noise voltage 0.1 | 22 | 22 | 22 | 22 |

The AWGN sweep also produced similar frame counts across the evaluated algorithms at matching noise settings. These preliminary tests did not establish a clear advantage for any equalizer. The number of transmitted frames in the reference recording was not independently established. The observed counts are not PDR values.

## 2. Controlled 64-QAM multipath experiments

Each run used a recording of 20 frames, 1,500-byte application payloads and 64-QAM 3/4.

### 2.1 Reflection without additional noise

| Equalizer | Valid frames | Decoding ratio |
|---|---:|---:|
| LS | 20 | 100% |
| LMS | 20 | 100% |
| COMB | 0 | 0% |
| STA | 20 | 100% |

Channel taps: `[1, 0, 0.5]`. COMB failed to decode the frames despite preamble detection. This indicates a downstream decoding failure under the tested conditions, not necessarily a failure of synchronization.

### 2.2 COMB reflection sweep

| Reflection amplitude | Valid frames |
|---:|---:|
| 0.10 | 20 |
| 0.15 | 20 |
| 0.175 | 19 |
| 0.19 | 0 |
| 0.50 | 0 |

The sharp decrease motivates further evaluation; it does not establish a universal threshold.

![COMB: successful decoding in the lower-reflection experiment.](../../prints/equalizer_analysis/multipath_64qam/190845.png)

*COMB: successful decoding in the lower-reflection experiment.*

![COMB: zero successfully decoded frames in a reflection-sweep run.](../../prints/equalizer_analysis/multipath_64qam/191053.webp)

*COMB: zero successfully decoded frames in a reflection-sweep run.*

### 2.3 Combined multipath and noise

With taps `[1, 0, 0.5]` and noise voltage 0.035:

| Equalizer | Valid frames | Mean reported SNR (dB) |
|---|---:|---:|
| LS | 20 | 29.92 |
| LMS | 13 | 29.99 |
| STA | 20 | 29.92 |
| COMB | Not tested | — |

Noise voltage is the channel-model setting, not a calibrated SNR. The results are specific to the tested recording and seed.

## 3. Controlled 64-QAM fading experiments

| Equalizer | 500 Hz | 1000 Hz | 2000 Hz |
|---|---:|---:|---:|
| LS | 7/20 | 1/20 | 1/20 |
| LMS | 18/20 | 18/20 | 10/20 |
| COMB | 18/20 | 16/20 | 5/20 |
| STA | 18/20 | 18/20 | 11/20 |

STA was the most consistent across the three tested Doppler settings, closely followed by LMS. LS showed substantially fewer successfully decoded frames under these time-varying conditions. The one-frame difference between STA and LMS at 2000 Hz is not sufficient to establish general superiority.

![STA: 18 valid frames at 1000 Hz.](../../prints/equalizer_analysis/fading_64qam/193444.png)

*STA: 18 valid frames at 1000 Hz.*

## 4. Real ADALM-Pluto reception

All four equalizers were exercised using real Wi-Fi traffic. Frame counts varied substantially between runs. Because traffic intensity and USB overflows were not controlled, these tests demonstrate reception capability rather than a reliable performance ranking.

## 5. Conclusion and limitations

The preliminary BPSK tests showed similar behaviour, while controlled 64-QAM experiments revealed important differences. STA and LMS performed well under the tested fading conditions; LS and STA retained all 20 frames in the selected combined multipath and noise test. COMB was sensitive to the tested reflection amplitude.

The limited sample size, channel seeds and homogeneous frame configuration prevent generalization to arbitrary wireless traffic. Further repeated, controlled trials are required. The reported SNR is calculated from successfully decoded frames and is not an independent channel SNR measurement.

## 6. Experimental evidence

Original CSV files: [baseline](baseline/results/), [noise](noise/results/), [multipath](multipath/results/), [fading](fading/results/), [Pluto](pluto/results/).

Three selected screenshots are embedded above and stored in [prints/equalizer_analysis](../../prints/equalizer_analysis/). The original CSV files provide the remaining experimental evidence.
