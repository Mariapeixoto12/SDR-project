# Dynamic Frame Length

## 1. Motivation

The original WiFi Sync Short implementation uses a fixed maximum forwarding limit of 43,200 samples. Shorter frames may therefore result in unnecessary samples being forwarded to subsequent receiver blocks. This experiment investigates whether forwarding can be reduced without compromising decoding.

## 2. Implementation

An experimental Embedded Python Sync Short block retains autocorrelation-based preamble detection, threshold and minimum plateau, CFO correction, subsequent-frame detection and maximum-length protection. A Frame Length Calculator obtains length and encoding information from the decoded SIGNAL field and sends feedback to the synchronization block.

## 3. Frame Length Calculation

The expected number of OFDM data symbols is:

`N_SYM = ceil((16 + 8 × LENGTH + 6) / N_DBPS)`

Here LENGTH is the PSDU length in bytes, N_DBPS is the number of data bits per OFDM symbol, and 16 and 6 are the SERVICE and TAIL bits respectively. At 20 MS/s, the expected PPDU length is:

`N_SAMPLES = 400 + 80 × N_SYM`

The initial 400 samples cover the preamble and SIGNAL symbol. Each data symbol occupies 80 samples, including the cyclic prefix.

![64-QAM: 57 data symbols and 4,960 PPDU samples](../../prints/dynamic_frame/qam_frame_length.png)

*64-QAM: 57 data symbols and 4,960 PPDU samples.*

## 4. Adaptive Forwarding Limit

The synchronization block uses feedback from previously processed frames to estimate the forwarding limit of subsequent frames:

`Adaptive limit = min(Maximum limit, Expected length + Safety margin)`

Safety margins of 200 and 400 samples were investigated. The fixed maximum remains a fallback. The monitoring-only implementation was first used to validate feedback before activating adaptive forwarding.

![Monitoring-only feedback for a 64-QAM frame](../../prints/dynamic_frame/qam_feedback.png)

*Monitoring-only feedback for a 64-QAM frame.*

## 5. Experimental Evaluation

Controlled recordings with 20 frames and 1,500-byte application payloads were used. BPSK 1/2 and 64-QAM 3/4 were tested under original and reduced fixed limits and adaptive limits with both safety margins. See [RESULTS.md](RESULTS.md) for measurements and screenshots.

## 6. Limitations

The feedback arrives after downstream SIGNAL processing. The mechanism learns from previously decoded frames rather than independently determining the exact limit of every newly detected frame. Its reliability with heterogeneous traffic has not been established. Reduced forwarding alone does not demonstrate reduced CPU utilization or execution time.

## 7. Integration Status

The adaptive implementation remains an independent experiment and was not integrated into the final ADALM-Pluto receiver. The local GRC and generated Python files should be checked against the tested adaptive revision before reproducing these experiments.

## Screenshot Archive

All archived experimental screenshots, including additional configurations and unsuccessful decoding attempts, are available in the [Dynamic Frame screenshot folder](../../prints/dynamic_frame/). Only selected figures are displayed above.
