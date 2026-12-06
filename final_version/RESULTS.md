# Final Version — Preliminary Experimental Results

## Over-the-air reception

The final receiver was tested with an ADALM-Pluto tuned to 2.412 GHz using the STA equalizer. The following values were recorded in two successive periodic reports from the same execution on 5 December 2026. They are cumulative snapshots, not independent trials or final stopped-run totals.

| Metric | First report | Second report |
|---|---:|---:|
| Elapsed time (s) | 5.27 | 10.39 |
| Valid MAC frames | 183 | 295 |
| Frames/s | 34.75 | 28.39 |
| Mean SNR (dB) | 24.37 | 24.27 |
| Mean CFO (Hz) | -3958.96 | -3779.82 |
| Mean absolute CFO (Hz) | 3958.96 | 3779.82 |

![Receiver statistics during over-the-air reception](../prints/final_version/pluto_receiver_statistics.png)

*Figure 1 — Cumulative STA receiver statistics and overflow indications during the preliminary run.*

## Frame distribution

The second periodic report contained the following distribution:

| Modulation | Decoded frames |
|---|---:|
| BPSK | 171 |
| QPSK | 42 |
| 16-QAM | 82 |
| 64-QAM | 0 |
| Total | 295 |

| MAC frame type | Decoded frames |
|---|---:|
| Control | 293 |
| Data | 2 |
| Management | 0 |
| Other | 0 |

The receiver successfully decoded multiple modulation schemes. No 64-QAM frames were recorded in this snapshot; this does not establish an inability to decode that modulation over the air.

## Interpretation and limitations

The results demonstrate successful reception and MAC decoding of real wireless traffic. They do not establish PDR, maximum sustainable throughput, or superiority of STA over the other equalizers. The traffic was uncontrolled and overflow indications (`O`) remained visible during the run, indicating that continuous acquisition was not guaranteed.

Reported SNR and CFO statistics describe decoded frames only. They are not independent measurements of the full RF channel.

## Data and validation

The available experimental CSV files are retained in [results/](results/). The exact CSV corresponding to the screenshot has not been independently matched here.

For final validation, check the device URI and frequency, regenerate Python from the GRC, run independent reception sessions with the desired equalizers, stop each session normally, and verify that the CSV files and plots are generated in this directory. Record any overflow indications alongside the results. No additional results are claimed until these tests have been performed.
