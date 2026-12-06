# Frame Size and Modulation — Experimental Results

## 1. Experimental Configuration

| Parameter | Value |
|---|---|
| Sample rate | 20 MHz |
| Offline playback rate (final tests) | 100,000 samples/s |
| Application payload | 1,500 bytes |
| Intended frames per recording | 20 |
| Additional channel impairments | None |
| Detection threshold / minimum plateau | 0.8 / 16 |
| Correlation window | 48 samples |

## 2. Recording Validation

| Recording | Original samples | Added zero samples | Padded samples | Candidate preambles |
|---|---:|---:|---:|---:|
| 64-QAM 3/4 | 118,784 | 2,000 | 120,784 | 20 |
| BPSK 1/2 | 845,312 | 5,000 | 850,312 | 20 |

The independent autocorrelation analysis found 20 candidates in each original recording. For 64-QAM, candidates were separated by 5,961 samples and each plateau lasted 127 samples. For BPSK, the separation was 42,281 samples. Candidate indices are analysis-window indices rather than exact physical frame-start positions.

![Independent preamble validation](../../prints/frame_size_modulation/qam_preamble_validation.png)

*Figure 1 — Twenty candidate preambles in the original 64-QAM recording.*

## 3. Synchronization Investigation (64-QAM)

| Summation method | Equalizer | Padding | Synchronization tags | Valid frames |
|---|---|---|---:|---:|
| Moving Average, max_iter 4096 | LS | No | 29 | 14/20 |
| Moving Average, max_iter 48 | LS | No | 20 | 19/20 |
| Moving Average, max_iter 48 | LS | Yes | 20 | 20/20 |
| Moving Average, max_iter 48 | LMS | Yes | 22 | 18/20 |
| FIR | LS | Yes | — | 20/20 |
| FIR | LMS | Yes | — | 20/20 |
| FIR | COMB | Yes | — | 20/20 |
| FIR | STA | Yes | — | 20/20 |

The extra tags observed with the moving-average implementation were inconsistent with the 20 independently detected candidates. Replacing the two summations with FIR filters restored successful decoding of all 20 frames for each tested equalizer. Tag counts for the final four FIR runs are not independently tabulated here.

## 4. Long BPSK Frames

An initial BPSK test with 2,000 appended zero samples decoded 19 of 20 frames using STA. After increasing the padding to 5,000 samples, a test with LS decoded all 20 frames.

![Final BPSK receiver statistics](../../prints/frame_size_modulation/bpsk_final_statistics.png)

*Figure 2 — LS decoding 20 BPSK data frames, with a measured execution time of 8.53 s.*

Because the equalizer and padding changed between these two tests, the improvement cannot be attributed exclusively to padding.

## 5. Final Controlled Results

| Modulation | Equalizer | Valid frames |
|---|---|---:|
| 64-QAM 3/4 | LS | 20/20 |
| 64-QAM 3/4 | LMS | 20/20 |
| 64-QAM 3/4 | COMB | 20/20 |
| 64-QAM 3/4 | STA | 20/20 |
| BPSK 1/2 | LS | 20/20 |

These counts apply to the controlled recordings, not to real wireless traffic. The extremely high SNR values in the clean recordings are not representative of a physical channel. Offline playback is throttled and does not establish real-time computational performance.

## 6. Experimental Data

- [All receiver CSV files](results/)
- [Moving Average LS, max_iter 4096](results/receiver_LS_20261205_182814_036939.csv)
- [Moving Average LS, max_iter 48](results/receiver_LS_20261205_183033_118773.csv)
- [Moving Average LS, padded](results/receiver_LS_20261205_183322_300324.csv)
- [Moving Average LMS, padded](results/receiver_LMS_20261205_183525_255089.csv)
- [Final BPSK LS](results/receiver_LS_20261205_215240_205463.csv)
- [Selected original screenshots](../../prints/frame_size_modulation/)

## 7. Conclusion

The controlled frame generator enabled validation with known frame counts and substantially different frame durations. The FIR-based synchronization implementation successfully decoded all tested frames in the final clean 64-QAM runs and in the final BPSK LS run. These recordings subsequently supported the multipath, fading and dynamic frame length experiments. The results motivated the use of FIR summation in the final receiver, without establishing a universal performance advantage under all channel conditions.
