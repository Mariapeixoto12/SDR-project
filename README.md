
# IEEE 802.11 OFDM Receiver — GNU Radio and ADALM-Pluto

## 1. Project Overview

This project focuses on the implementation, development and experimental evaluation of an IEEE 802.11 OFDM receiver using GNU Radio and Software Defined Radio (SDR).

The receiver was progressively developed throughout eight weekly stages, starting with frame detection and synchronization and progressing towards the reception and decoding of real Wi-Fi signals using the ADALM-Pluto.

Following the initial implementation, several improvements were investigated to evaluate synchronization reliability, channel equalization, sample processing and receiver interoperability.

## 2. Project Objectives

- Understand the physical layer of IEEE 802.11 OFDM communications.
- Implement frame detection and synchronization mechanisms.
- Perform carrier frequency offset estimation and correction.
- Implement OFDM demodulation and channel equalization.
- Decode SIGNAL fields and MAC frames.
- Receive and decode real over-the-air Wi-Fi transmissions.
- Evaluate receiver performance under different channel conditions.
- Investigate improvements to the original receiver architecture.
- Implement automated experimental data collection and analysis.

## 3. Technologies and Tools

| Technology | Application |
|---|---|
| GNU Radio | Signal processing and receiver implementation |
| GNU Radio Companion | Flowgraph development |
| Python | Custom processing blocks and experimental analysis |
| gr-ieee802-11 | IEEE 802.11 physical and MAC layer processing |
| ADALM-Pluto | Over-the-air Wi-Fi reception |
| NumPy | Numerical processing and signal generation |
| Pandas | Experimental data analysis |
| Matplotlib | Results visualization |
| Git and GitHub | Version control and documentation |

## 4. Final Receiver

The final implementation is available in the [final_version](final_version/) directory.

**Main flowgraph:** [week8_final_pluto.grc](final_version/week8_final_pluto.grc)

The final receiver includes:

- Real-time reception using the ADALM-Pluto.
- Autocorrelation-based frame detection.
- Symmetric autocorrelation normalization.
- FIR-based correlation and energy accumulation.
- Short and long preamble synchronization.
- Carrier frequency offset correction.
- OFDM demodulation.
- Runtime equalizer selection.
- SIGNAL and MAC frame decoding.
- Automatic receiver statistics collection.
- CSV export and experimental results visualization.

Detailed information:

- [Final receiver documentation](final_version/README.md)
- [Final receiver experimental results](final_version/RESULTS.md)

### Preliminary Over-the-Air Results

During a preliminary Wi-Fi reception experiment, the receiver successfully decoded 295 MAC frames within 10.39 seconds.

| Metric | Observed value |
|---|---:|
| Valid MAC frames | 295 |
| Observation time | 10.39 s |
| Mean SNR | 24.27 dB |
| Frame decoding rate | 28.39 frames/s |

These measurements correspond to a periodic statistics report during reception and not to a complete controlled transmission experiment.

## 5. Weekly Development

The initial receiver was progressively implemented and validated throughout eight development stages.

| Week | Development stage | Documentation |
|---|---|---|
| Week 1 | Frame detection and autocorrelation | [Week 1](week1/) |
| Week 2 | Short preamble synchronization | [Week 2](week2/) |
| Week 3 | Long preamble synchronization | [Week 3](week3/) |
| Week 4 | OFDM demodulation and FFT processing | [Week 4](week4/) |
| Week 5 | Channel equalization | [Week 5](week5/) |
| Week 6 | SIGNAL field processing | [Week 6](week6/) |
| Week 7 | MAC frame decoding and statistics | [Week 7](week7/) |
| Week 8 | ADALM-Pluto interoperability | [Week 8](week8/) |

These directories preserve the progressive development of the receiver and its intermediate implementations.

## 6. Receiver Improvements

Following the initial implementation, additional experiments were developed to investigate receiver performance and identify opportunities for improvement.

### 6.1. Equalizer Analysis

Four channel equalization algorithms were evaluated:

- Least Squares (LS)
- Least Mean Squares (LMS)
- Comb (COMB)
- Spectral Temporal Averaging (STA)

The experiments considered reference signals, additive noise, multipath propagation, time-varying fading and real Wi-Fi reception.

Controlled recordings with higher-order modulation allowed more significant performance differences to be observed between the equalizers.

The multipath and fading experiments using 64-QAM provided particularly relevant results.

- [Implementation and methodology](melhoramentos/equalizer_analysis/EQUALIZER_ANALYSIS.md)
- [Experimental results](melhoramentos/equalizer_analysis/RESULTS.md)

### 6.2. Frame Size and Modulation

A controlled frame generation mechanism was implemented to evaluate receiver behaviour with known numbers of transmitted frames.

The experiments considered 1,500-byte application payloads using BPSK and 64-QAM modulation.

During this evaluation, unexpected synchronization detections were observed in the Moving Average implementation.

Replacing the Moving Average blocks with FIR filters, together with the revised normalization and recording padding, resulted in successful decoding of all 20 transmitted frames in the selected controlled tests.

The FIR-based implementation was subsequently retained in the final receiver.

- [Implementation and methodology](melhoramentos/frame_size_modulation/FRAME_SIZE_MODULATION.md)
- [Experimental results](melhoramentos/frame_size_modulation/RESULTS.md)

### 6.3. Dynamic Frame Length

An experimental synchronization block was developed to investigate adaptive sample forwarding limits.

The mechanism uses information obtained from previously decoded frames to estimate the forwarding limit of subsequent frames.

Using a safety margin of 400 samples, the following reductions in forwarded samples were obtained:

| Modulation | Sample reduction | Valid frames |
|---|---:|---:|
| BPSK 1/2 | 1.46% | 20/20 |
| 64-QAM 3/4 | 9.83% | 20/20 |

These results were obtained under controlled conditions with homogeneous frame configurations.

The implementation remains an independent experimental improvement and was not integrated into the final real-time receiver.

- [Implementation and methodology](melhoramentos/dynamic_frame/DYNAMIC_FRAME.md)
- [Experimental results](melhoramentos/dynamic_frame/RESULTS.md)

### 6.4. Interactive Receiver

An interactive receiver was developed to allow runtime selection of the channel equalization algorithm.

The implementation includes:

- Graphical equalizer selection.
- Runtime algorithm switching.
- Independent statistics for each equalizer selection.
- Automatic CSV generation.
- Optional autocorrelation visualization.

This functionality was incorporated into the final ADALM-Pluto receiver.

- [Implementation and methodology](melhoramentos/interactive_receiver/INTERACTIVE_RECEIVER.md)
- [Experimental results](melhoramentos/interactive_receiver/RESULTS.md)

## 7. Repository Structure

    SDR-project/
    |
    |-- final_version/
    |   |-- README.md
    |   |-- RESULTS.md
    |   |-- week8_final_pluto.grc
    |   |-- analyze_results.py
    |   `-- results/
    |
    |-- melhoramentos/
    |   |-- equalizer_analysis/
    |   |   |-- baseline/
    |   |   |-- noise/
    |   |   |-- multipath/
    |   |   |-- fading/
    |   |   `-- pluto/
    |   |-- frame_size_modulation/
    |   |-- dynamic_frame/
    |   `-- interactive_receiver/
    |
    |-- experiments/
    |-- prints/
    |-- week1/
    |-- week2/
    |-- week3/
    |-- week4/
    |-- week5/
    |-- week6/
    |-- week7/
    |-- week8/
    `-- README.md

## 8. Running the Final Receiver

### Requirements

- GNU Radio
- gr-ieee802-11
- GNU Radio IIO support
- ADALM-Pluto
- Python
- NumPy
- Pandas
- Matplotlib

Pandas and Matplotlib are required for the experimental analysis script.

### Receiver Execution

1. Connect the ADALM-Pluto to the computer.
2. Open the Radioconda Prompt.
3. Identify the available SDR device:

       iio_info -s

4. Open GNU Radio Companion.
5. Open `final_version/week8_final_pluto.grc`.
6. Update the PlutoSDR device URI if necessary.
7. Configure the receiver frequency according to the selected Wi-Fi channel.
8. Generate and execute the flowgraph.
9. Select the desired equalization algorithm.
10. Monitor the decoded MAC frames and receiver statistics.

The receiver operates with a sampling rate of 20 MS/s, corresponding to the legacy 20 MHz IEEE 802.11 OFDM physical layer.

## 9. Experimental Data Analysis

The receiver automatically exports experimental data to CSV files.

The collected information includes:

- Number of decoded MAC frames.
- Signal-to-noise ratio (SNR).
- Carrier frequency offset (CFO).
- Modulation and coding scheme.
- Data rate.
- MAC frame type and subtype.
- Frame length.
- Elapsed reception time.
- Selected equalization algorithm.

To generate the experimental plots, execute the following command from the repository root:

    python final_version/analyze_results.py

The generated plots and statistical summaries are stored in the corresponding results directory.

## 10. Experimental Limitations

The following limitations were identified throughout the project:

- USB throughput and processing constraints may cause SDR sample overflows.
- Real Wi-Fi traffic is uncontrolled and varies between experiments.
- Packet Delivery Ratio cannot be established without a known number of transmitted frames.
- Reported SNR values depend on the equalization implementation.
- Offline execution times with Throttle blocks do not directly represent computational efficiency.
- Runtime equalizer switching may introduce transient effects.
- The adaptive frame length mechanism requires additional validation under heterogeneous traffic conditions.

These limitations were considered when interpreting the experimental results and selecting the improvements integrated into the final receiver.

## 11. Conclusion

The project successfully demonstrated the progressive implementation of an IEEE 802.11 OFDM receiver and its interoperability with real Wi-Fi transmissions using the ADALM-Pluto.

The additional experiments enabled the evaluation of different equalization algorithms, the identification of synchronization issues and the development of an interactive receiver with automated experimental data collection.

The final implementation incorporates the improvements selected for real-time operation, while independent experimental implementations are preserved for further evaluation.

## 12. References

- B. Bloessl, M. Segata, C. Sommer and F. Dressler, "An IEEE 802.11a/g/p OFDM Receiver for GNU Radio," ACM SIGCOMM Workshop on Software Radio Implementation Forum, 2013.
- [GNU Radio](https://www.gnuradio.org/)
- [gr-ieee802-11](https://github.com/bastibl/gr-ieee802-11)
- [ADALM-Pluto](https://www.analog.com/en/resources/evaluation-hardware-and-software/evaluation-boards-kits/adalm-pluto.html)
