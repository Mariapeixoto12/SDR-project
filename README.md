
# IEEE 802.11 OFDM Receiver

### GNU Radio and ADALM-Pluto

## Project Overview

This project focuses on the development and experimental evaluation of an IEEE 802.11 OFDM receiver using GNU Radio and Software Defined Radio (SDR).

The receiver was progressively developed throughout eight weekly stages, covering frame detection, synchronization, OFDM demodulation, channel equalization and MAC frame decoding.

The implementation was subsequently extended to support over-the-air Wi-Fi reception using the ADALM-Pluto, together with additional receiver enhancements and automated experimental data analysis.

## Final Receiver

The final implementation combines the receiver developed throughout the weekly stages with the selected enhancements.

**[Access the Final Receiver](final_version/)**

- [GNU Radio Flowgraph](final_version/week8_final_pluto.grc)
- [Receiver Documentation](final_version/README.md)
- [Experimental Results](final_version/RESULTS.md)

## Weekly Development

| Week | Development Stage | Documentation |
|---|---|---|
| Week 1 | Frame Detection and Autocorrelation | [Access](week1/) |
| Week 2 | Short Preamble Synchronization | [Access](week2/) |
| Week 3 | Long Preamble Synchronization | [Access](week3/) |
| Week 4 | OFDM Demodulation and FFT | [Access](week4/) |
| Week 5 | Channel Equalization | [Access](week5/) |
| Week 6 | SIGNAL Field Processing | [Access](week6/) |
| Week 7 | MAC Frame Decoding | [Access](week7/) |
| Week 8 | ADALM-Pluto Interoperability | [Access](week8/) |

## Receiver Enhancements

| Enhancement | Documentation |
|---|---|
| Controlled Frame Generation and Synchronization Reliability | [Access](melhoramentos/frame_size_modulation/) |
| Channel Equalization Performance | [Access](melhoramentos/equalizer_analysis/) |
| Adaptive Frame Length Processing | [Access](melhoramentos/dynamic_frame/) |
| Runtime Equalizer Selection | [Access](melhoramentos/interactive_receiver/) |

## Running the Receiver

### ADALM-Pluto Connection

Both IP and USB connections were investigated during development. As the IP connection did not work as expected in our experimental setup, the USB connection was selected.

To identify the ADALM-Pluto URI, run the following command in the Radioconda Prompt:

```bash
iio_info -s
```

Insert the corresponding USB address (`usb:x.x.x`) into the `IIO context URI` field of the PlutoSDR Source block.

### Wi-Fi Configuration

To identify the Wi-Fi network configuration, run:

```powershell
netsh wlan show interfaces
```

Identify the Wi-Fi channel and select the corresponding center frequency.

| Wi-Fi Channel | Frequency (MHz) | Frequency (Hz) |
|---:|---:|---:|
| 1 | 2412 | 2412000000 |
| 2 | 2417 | 2417000000 |
| 3 | 2422 | 2422000000 |
| 4 | 2427 | 2427000000 |
| 5 | 2432 | 2432000000 |
| 6 | 2437 | 2437000000 |
| 7 | 2442 | 2442000000 |
| 8 | 2447 | 2447000000 |
| 9 | 2452 | 2452000000 |
| 10 | 2457 | 2457000000 |
| 11 | 2462 | 2462000000 |
| 12 | 2467 | 2467000000 |
| 13 | 2472 | 2472000000 |

Update the corresponding frequency in both GNU Radio blocks:

- **PlutoSDR Source:** LO Frequency.
- **WiFi Frame Equalizer:** Frequency.

### Generating Results and Plots

From the project root directory, execute:

```bash
python final_version/analyze_results.py
```

If the required libraries are missing, install them using:

```bash
python -m pip install pandas matplotlib
```

## References

- B. Bloessl, M. Segata, C. Sommer and F. Dressler, [An IEEE 802.11a/g/p OFDM Receiver for GNU Radio](https://doi.org/10.1145/2491246.2491248), 2013.
- [GNU Radio](https://www.gnuradio.org/)
- [gr-ieee802-11](https://github.com/bastibl/gr-ieee802-11)
- [ADALM-Pluto](https://www.analog.com/en/resources/evaluation-hardware-and-software/evaluation-boards-kits/adalm-pluto.html)
