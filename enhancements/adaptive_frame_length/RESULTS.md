# Dynamic Frame Length — Experimental Results

## 1. Experimental Configuration

Each recording contained 20 frames with a 1,500-byte application payload (1,528-byte PSDU). The receiver used LS equalization, 20 MS/s nominal sampling, 100,000 samples/s playback, threshold 0.8 and minimum plateau 16. No additional channel impairments were introduced.

| Modulation | Coding rate | Data bits/symbol | Data symbols | Expected PPDU samples |
|---|---|---:|---:|---:|
| BPSK | 1/2 | 24 | 511 | 41,280 |
| 64-QAM | 3/4 | 216 | 57 | 4,960 |

## 2. 64-QAM Results

Input: 120,784 samples.

| Configuration | Valid frames | Forwarded samples | Execution time (s) |
|---|---:|---:|---:|
| Fixed 43,200 | 20/20 | 120,224 | 1.27 |
| Fixed 42,000 | 20/20 | 120,224 | 1.31 |
| Adaptive +400 | 20/20 | 108,402 | 1.27 |
| Adaptive +200 | 1/20 | 104,001 | 1.25 |

![Adaptive forwarding statistics: 108,402 forwarded samples](../../prints/dynamic_frame/qam_adaptive_400_forwarding.png)

*Adaptive forwarding statistics: 108,402 forwarded samples.*

![Receiver statistics: only one valid frame](../../prints/dynamic_frame/qam_adaptive_200_decoding.png)

*Receiver statistics: only one valid frame.*

The 400-sample margin retained all 20 frames; the 200-sample margin did not, despite detection of all 20 preambles.

## 3. BPSK Results

Input: 850,312 samples.

| Configuration | Valid frames | Forwarded samples | Execution time (s) |
|---|---:|---:|---:|
| Fixed 43,200 | 20/20 | 846,539 | 8.58 |
| Fixed 42,000 | 20/20 | 840,000 | 10.02 |
| Fixed 41,680 | 20/20 | 833,600 | 8.61 |
| Adaptive +400 | 20/20 | 834,201 | 9.06 |
| Adaptive +200 | 18/20 | 830,401 | 8.55 |

![BPSK receiver statistics: 20 valid frames](../../prints/dynamic_frame/bpsk_adaptive_400_decoding.png)

*BPSK receiver statistics: 20 valid frames.*

The reduced fixed limit performed slightly better in sample count than the adaptive +400 configuration for this particular homogeneous BPSK recording.

## 4. Reduction in Forwarded Samples

`Reduction (%) = 100 × (N_fixed - N_adaptive) / N_fixed`

| Modulation | Margin | Samples saved | Reduction | Valid frames |
|---|---:|---:|---:|---:|
| 64-QAM | 400 | 11,822 | 9.83% | 20/20 |
| 64-QAM | 200 | 16,223 | 13.49% | 1/20 |
| BPSK | 400 | 12,338 | 1.46% | 20/20 |
| BPSK | 200 | 16,138 | 1.91% | 18/20 |

The 400-sample margin provided the best observed adaptive trade-off between forwarding reduction and decoding reliability in these recordings. It is not necessarily optimal for other configurations.

## 5. Feedback and Limitations

For adaptive 64-QAM with margin 400, 20 preambles and 20 feedback messages were recorded, with 18 adaptive frames and 18 adaptive stops, no invalid feedback and no length mismatches. Feedback is asynchronous and based on previously processed frames; successful results with homogeneous traffic do not establish reliability for mixed frame lengths or modulation schemes. Execution times are affected by throttling, and CPU utilization was not measured.

## 6. Raw Experimental Data

Original CSV files are retained in [results/](results/). Selected identified runs:

- [64-QAM fixed 43,200](results/receiver_LS_20261205_220934_853290.csv)
- [64-QAM adaptive +400](results/receiver_LS_20261205_221806_778240.csv)

Other measurements are recorded in the experimental screenshots and remaining CSV files. The screenshots supplement the CSV files, which contain decoded-frame statistics rather than all synchronization counters.

## 7. Conclusion

The adaptive +400 configuration reduced forwarded samples by 9.83% for 64-QAM and 1.46% for BPSK while decoding all 20 frames in both recordings. The smaller margin compromised decoding. The method remains experimental and was not integrated into the final receiver.

## Screenshot Archive

All archived experimental screenshots, including additional configurations and unsuccessful decoding attempts, are available in the [Dynamic Frame screenshot folder](../../prints/dynamic_frame/). Only selected figures are displayed above.
