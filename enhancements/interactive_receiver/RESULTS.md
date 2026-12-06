# Interactive Receiver — Experimental Results

## 1. Validation procedure

The receiver was operated with the ADALM-Pluto and the equalizer was changed during reception. The objective was to verify runtime switching, continued frame reception and separate CSV logging, rather than establish the best equalizer.

## 2. Observed behavior

| Test | Observation |
|---|---|
| Runtime algorithm changes | LS, COMB, STA and LMS were selected during reception. |
| Continued reception | Valid MAC frames were reported after switching. |
| Statistics segmentation | The counter reported the preceding segment and started a new one. |
| CSV logging | Separate timestamped files were generated for the selected algorithms. |

![Runtime switch and receiver statistics](../../prints/interactive_receiver/runtime_switch_1.png)

*Figure 1 — Terminal output during an equalizer transition.*

![Further runtime switch and new statistics](../../prints/interactive_receiver/runtime_switch_2.png)

*Figure 2 — Subsequent transition and receiver statistics.*

## 3. Discussion

The tests demonstrate interactive selection and logging without manually restarting the flowgraph. They do not establish comparative decoding performance: real Wi-Fi traffic varies over time and the receiver experienced sample overflows during over-the-air testing. The number of transmitted frames was not controlled, so packet delivery ratio cannot be inferred. Furthermore, frames in flight during switching may be associated with the wrong equalizer label.

## 4. Experimental evidence

The original CSV files are retained in the [results directory](results/). The selected screenshots illustrate runtime operation rather than a controlled performance benchmark.

## 5. Conclusion

Runtime equalizer selection and segmented statistics were demonstrated during reception. This functionality is useful for demonstrations and exploratory testing; independent controlled experiments remain necessary for quantitative comparisons.
