# Equalizer Analysis

## Objective

The four equalization algorithms available in the IEEE 802.11 receiver (LS, LMS, COMB and STA) were compared under reference, AWGN, multipath, fading and real over-the-air reception conditions.

## Experimental approach

Initial experiments used the BPSK reference recording from Week 5. As the four algorithms generally produced similar frame counts, subsequent experiments used controlled 64-QAM 3/4 recordings to investigate differences under more demanding conditions.

The controlled recording contained 20 frames with 1,500-byte application payloads. The padded recording generated in the [Frame Size and Modulation experiment](../frame_size_modulation/) was used as input. The receiver operated with a nominal sample rate of 20 MHz and symmetric autocorrelation normalization using FIR filters in the controlled 64-QAM tests.

## Channel models

For multipath, a direct path and delayed replica were introduced using channel taps `[1, 0, a]`. At 20 MHz, the replica delay is 100 ns. The reflection amplitude and additional noise voltage were varied.

For fading, a flat Rayleigh fading model with eight sinusoids and normalized Doppler frequency `f_D / 20e6` was used. Doppler frequencies of 500, 1000 and 2000 Hz were evaluated with no additional AWGN in the controlled 64-QAM runs.

## Evaluation criteria

The main metric was the number of successfully decoded MAC frames. For the controlled recordings, the denominator was 20 transmitted frames. SNR and CFO estimates were recorded as supplementary metrics. COMB consistently reported 42 dB SNR, so this value was not used for direct SNR comparisons.

The initial reference recording did not have an independently established transmitted-frame count. Real Pluto reception was also uncontrolled, so neither provides a reliable comparative PDR.

## Reproduction

The original flowgraphs and CSV files are retained in [baseline](baseline/), [noise](noise/), [multipath](multipath/), [fading](fading/) and [pluto](pluto/). Check File Source paths after moving the directories and regenerate Python from the GRC files before executing.

See [experimental results](RESULTS.md) and the [selected screenshots](../../prints/equalizer_analysis/).
