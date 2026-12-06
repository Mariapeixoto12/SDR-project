# Interactive Receiver

## 1. Objective

The interactive receiver allows the equalization algorithm to be changed during an active reception session, without stopping and restarting the GNU Radio flowgraph.

## 2. Runtime selection

A QT GUI Chooser controls the integer variable `eq_algorithm`:

| Value | Algorithm |
|---:|---|
| 0 | LS |
| 1 | LMS |
| 2 | COMB |
| 3 | STA |

The inspected generated Python version starts with LMS. The chooser callback invokes `set_eq_algorithm`, which updates the MAC Frame Counter and calls `set_algorithm` on the WiFi Frame Equalizer.

The receiver retains the same synchronization and decoding chain when the equalization algorithm changes.

## 3. Statistics and CSV logging

The MAC Frame Counter uses a property setter to detect changes in the selected equalizer. When the receiver is running, it reports the previous segment's statistics, closes its CSV file, updates the algorithm label, resets the counters and opens a new timestamped CSV. A reentrant lock protects the counter's shared state.

CSV files are stored in the `results` directory relative to the generated Embedded Python Block file.

## 4. Optional visualization

A QT GUI Time Sink provides a diagnostic view of the normalized autocorrelation metric. The visualization can be disabled in GRC to avoid unnecessary GUI processing.

![Autocorrelation diagnostic with a visible detection plateau](../../prints/interactive_receiver/autocorrelation_plateau.png)

*Figure 1 — Diagnostic autocorrelation display during receiver development.*

## 5. Integration and limitations

Runtime selection is useful for interactive demonstrations and exploratory reception. The counter label is updated before the equalizer itself in the inspected generated callback. Frames already in flight or queued at a switch may therefore be attributed to the wrong segment. Independent runs with controlled input are preferable for quantitative equalizer comparisons.

See [RESULTS.md](RESULTS.md) for experimental validation. The final receiver is maintained separately in [final_version](../../final_version/).
