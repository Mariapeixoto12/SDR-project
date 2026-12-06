# Recetor OFDM IEEE 802.11

### GNU Radio e ADALM-Pluto

## Enquadramento do Projeto

Este projeto centra-se no desenvolvimento e na avaliação experimental de um recetor OFDM IEEE 802.11, utilizando GNU Radio e Software Defined Radio (SDR).

O recetor foi desenvolvido progressivamente ao longo de oito semanas, abrangendo a deteção de tramas, a sincronização, a desmodulação OFDM, a equalização do canal e a descodificação de tramas MAC.

Posteriormente, o recetor foi adaptado para permitir a receção de sinais Wi-Fi pelo ar, utilizando o ADALM-Pluto. Foram ainda desenvolvidos e avaliados diversos melhoramentos, bem como mecanismos de recolha e análise automática de resultados experimentais.

## Recetor Final

A versão final reúne a implementação desenvolvida ao longo das oito semanas e os melhoramentos selecionados.

**[Aceder à versão final do recetor](final_version/)**

- [Circuito GNU Radio](final_version/week8_final_pluto.grc)
- [Implementação e configuração](https://github.com/Mariapeixoto12/SDR-project/wiki/Final-Receiver-Implementation)
- [Resultados experimentais](https://github.com/Mariapeixoto12/SDR-project/wiki/Final-Receiver-Results)

## Desenvolvimento Semanal

| Semana | Etapa de desenvolvimento | Código-fonte |
|---|---|:---:|
| Semana 1 | [Deteção de tramas e autocorrelação](https://github.com/Mariapeixoto12/SDR-project/wiki/Week-1-%E2%80%90-Frame-Detection) | [week1/](week1/) |
| Semana 2 | [Sincronização do preâmbulo curto](https://github.com/Mariapeixoto12/SDR-project/wiki/Week-2) | [week2/](week2/) |
| Semana 3 | [Sincronização do preâmbulo longo](https://github.com/Mariapeixoto12/SDR-project/wiki/Week-3) | [week3/](week3/) |
| Semana 4 | [Desmodulação OFDM e FFT](https://github.com/Mariapeixoto12/SDR-project/wiki/Week-4) | [week4/](week4/) |
| Semana 5 | [Equalização do canal](https://github.com/Mariapeixoto12/SDR-project/wiki/Week-5) | [week5/](week5/) |
| Semana 6 | [Processamento do campo SIGNAL](https://github.com/Mariapeixoto12/SDR-project/wiki/Week-6) | [week6/](week6/) |
| Semana 7 | [Descodificação de tramas MAC](https://github.com/Mariapeixoto12/SDR-project/wiki/Week-7) | [week7/](week7/) |
| Semana 8 | [Interoperabilidade com o ADALM-Pluto](https://github.com/Mariapeixoto12/SDR-project/wiki/Week-8) | [week8/](week8/) |

## Melhoramentos e Estudos Experimentais

| Melhoramento / Estudo | Código-fonte |
|---|:---:|
| [Geração controlada de tramas e melhoria da sincronização](https://github.com/Mariapeixoto12/SDR-project/wiki/Controlled-Frame-Generation-and-Synchronization-Reliability) | [Código](enhancements/frame_generation_sync/) |
| [Avaliação do desempenho dos equalizadores](https://github.com/Mariapeixoto12/SDR-project/wiki/Channel-Equalization-Performance) | [Código](enhancements/equalizer_performance/) |
| [PDR em função do SNR](https://github.com/Mariapeixoto12/SDR-project/wiki/Packet-Delivery-Ratio) | [Código](enhancements/pdr_analysis/) |
| [Processamento adaptativo do comprimento das tramas](https://github.com/Mariapeixoto12/SDR-project/wiki/Adaptive-Frame-Length-Processing) | [Código](enhancements/adaptive_frame_length/) |
| [Deteção e descodificação de tramas consecutivas](https://github.com/Mariapeixoto12/SDR-project/wiki/Consecutive-Frame-Detection) | [Código](enhancements/consecutive_frames/) |
| [Seleção dinâmica do equalizador](https://github.com/Mariapeixoto12/SDR-project/wiki/Runtime-Equalizer-Selection) | [Código](enhancements/interactive_receiver/) |
| [Comparação do desempenho dos recetores](https://github.com/Mariapeixoto12/SDR-project/wiki/Week-8-Receiver-Comparison) | [Código e medições](week8/comparacao/) |

## Execução do Recetor

### Ligação ao ADALM-Pluto

Durante o desenvolvimento do projeto, foram testadas ligações através de IP e USB. Uma vez que a ligação por IP não apresentou o funcionamento esperado, optámos pela ligação através de USB.

Para identificar o URI do ADALM-Pluto, executar no Radioconda Prompt:

```bash
iio_info -s
```

Introduzir o endereço USB correspondente (`usb:x.x.x`) no campo `IIO context URI` do bloco PlutoSDR Source.

### Configuração da rede Wi-Fi

Para consultar a configuração da rede Wi-Fi, executar:

```powershell
netsh wlan show interfaces
```

| Canal Wi-Fi | Frequência (MHz) | Frequência (Hz) |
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

Atualizar a frequência nos seguintes blocos do GNU Radio:

- **PlutoSDR Source:** LO Frequency.
- **WiFi Frame Equalizer:** Frequency.

### Execução do circuito

1. Abrir o ficheiro `final_version/week8_final_pluto.grc` no GNU Radio.
2. Configurar o URI do ADALM-Pluto e a frequência central.
3. Gerar o código Python (F5).
4. Executar o circuito (F6).
5. Selecionar o equalizador pretendido.

### Geração de resultados e gráficos

A partir da pasta principal do projeto, executar:

```bash
python final_version/analyze_results.py
```

Para analisar um ficheiro CSV específico:

```bash
python final_version/analyze_results.py caminho_do_ficheiro.csv
```

Caso as bibliotecas necessárias não estejam instaladas:

```bash
python -m pip install pandas matplotlib
```

## Documentação

Toda a fundamentação teórica, implementação e avaliação experimental encontra-se disponível na Wiki do projeto.

**[Aceder à Wiki](https://github.com/Mariapeixoto12/SDR-project/wiki)**

## Referências

- B. Bloessl, M. Segata, C. Sommer e F. Dressler, [An IEEE 802.11a/g/p OFDM Receiver for GNU Radio](https://doi.org/10.1145/2491246.2491248), 2013.
- [GNU Radio](https://www.gnuradio.org/)
- [gr-ieee802-11](https://github.com/bastibl/gr-ieee802-11)
- [ADALM-Pluto](https://www.analog.com/en/resources/evaluation-hardware-and-software/evaluation-boards-kits/adalm-pluto.html)
