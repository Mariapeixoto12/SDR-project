# Recetor OFDM IEEE 802.11

### GNU Radio e ADALM-Pluto

## Enquadramento do Projeto

Este projeto centra-se no desenvolvimento, implementação e avaliação experimental de um recetor OFDM IEEE 802.11, utilizando GNU Radio e Software Defined Radio (SDR).

O recetor foi desenvolvido progressivamente ao longo de oito semanas, abrangendo a deteção de tramas, a sincronização temporal e em frequência, a desmodulação OFDM, a equalização do canal e a descodificação de tramas MAC.

Posteriormente, adaptámos o recetor para permitir a receção de sinais Wi-Fi reais através do ADALM-Pluto. Desenvolvemos e avaliámos ainda diferentes melhoramentos, bem como mecanismos de recolha e análise automática dos resultados experimentais.

## Recetor Final

A versão final reúne a implementação desenvolvida ao longo das oito semanas e os melhoramentos selecionados com base nos resultados experimentais.

**ADALM-Pluto → Sync Short → Sync Long → FFT → Frame Equalizer → MAC Decoder → MAC Frame Counter**

### Funcionalidades

- Receção e descodificação de sinais Wi-Fi reais.
- Sincronização temporal e correção do desvio de frequência.
- Melhoria da descodificação de tramas consecutivas.
- Seleção dinâmica do algoritmo de equalização.
- Monitorização das estatísticas de receção.
- Exportação automática dos resultados e geração de gráficos.

### Implementação e documentação

- [Código-fonte do recetor final](final_version/)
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

Para além do desenvolvimento semanal, investigámos diferentes limitações do recetor e avaliámos experimentalmente possíveis soluções.

| Melhoramento / Estudo | Implementação |
|---|:---:|
| [Geração controlada de tramas e melhoria da sincronização](https://github.com/Mariapeixoto12/SDR-project/wiki/Controlled-Frame-Generation-and-Synchronization-Reliability) | [Código](enhancements/frame_generation_sync/) |
| [Avaliação do desempenho dos equalizadores](https://github.com/Mariapeixoto12/SDR-project/wiki/Channel-Equalization-Performance) | [Código](enhancements/equalizer_performance/) |
| [PDR em função do SNR para diferentes modulações](https://github.com/Mariapeixoto12/SDR-project/wiki/Packet-Delivery-Ratio) | [Código](enhancements/pdr_analysis/) |
| [Processamento adaptativo do comprimento das tramas](https://github.com/Mariapeixoto12/SDR-project/wiki/Adaptive-Frame-Length-Processing) | [Código](enhancements/adaptive_frame_length/) |
| [Deteção e descodificação de tramas consecutivas](https://github.com/Mariapeixoto12/SDR-project/wiki/Consecutive-Frame-Detection) | [Código](enhancements/consecutive_frames/) |
| [Seleção dinâmica do equalizador](https://github.com/Mariapeixoto12/SDR-project/wiki/Runtime-Equalizer-Selection) | [Código](enhancements/interactive_receiver/) |
| [Comparação do desempenho dos recetores](https://github.com/Mariapeixoto12/SDR-project/wiki/Week-8-Receiver-Comparison) | [Código e medições](week8/comparacao/) |

A integração dos melhoramentos na versão final teve em consideração os resultados experimentais, a fiabilidade da descodificação e a complexidade introduzida no recetor.

## Validação Experimental

| Ensaio | Principal resultado |
|---|---|
| [Receção de sinais Wi-Fi reais](https://github.com/Mariapeixoto12/SDR-project/wiki/Final-Receiver-WiFi-Reception) | 1196 tramas MAC válidas numa captura |
| [Tramas consecutivas](https://github.com/Mariapeixoto12/SDR-project/wiki/Consecutive-Frame-Detection-Results) | Aumento do PDR de 5% para 100% para um intervalo de 10,05 µs, em condições controladas |
| [Seleção dinâmica do equalizador](https://github.com/Mariapeixoto12/SDR-project/wiki/Final-Receiver-Equalizer-Validation) | Alteração do equalizador sem reiniciar o recetor |
| [Validação com Wireshark](https://github.com/Mariapeixoto12/SDR-project/wiki/Final-Receiver-Wireshark) | Encaminhamento e interpretação das tramas descodificadas |
| [Estudo do ganho do Pluto](https://github.com/Mariapeixoto12/SDR-project/wiki/Final-Receiver-Gain-Analysis) | Melhores medianas de tramas válidas e SNR médio com ganho manual de 40 dB nas condições testadas |

Os testes com sinais controlados permitiram avaliar quantitativamente o desempenho do recetor, enquanto os ensaios com o ADALM-Pluto permitiram validar o funcionamento da cadeia de receção em condições reais.

[Consultar os ficheiros CSV e gráficos experimentais](final_version/results/)

## Execução do Recetor

### Requisitos

- GNU Radio com QT GUI.
- Módulo gr-ieee802-11.
- Suporte IIO para ADALM-Pluto.
- ADALM-Pluto e antena de receção.
- Python com NumPy, pandas e matplotlib.

### Ligação ao ADALM-Pluto

Durante o desenvolvimento do projeto, testámos ligações através de IP e USB. Optámos pela ligação através de USB, uma vez que a ligação por IP não apresentou o funcionamento esperado.

Para identificar o URI do ADALM-Pluto, executar no Radioconda Prompt:

```bash
iio_info -s
```

Introduzir o endereço USB correspondente (`usb:x.x.x`) no campo `IIO context URI` do bloco PlutoSDR Source.

### Configuração da rede Wi-Fi

Para identificar o canal da rede Wi-Fi à qual o computador está ligado, executar:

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

### Configuração inicial

| Parâmetro | Valor |
|---|---|
| Sample Rate | 20 MS/s |
| Frequência central | 2,437 GHz |
| RF Bandwidth | 20 MHz |
| Gain Mode | Slow Attack |
| Equalizador inicial | STA |
| Sync Length / Input Delay | 240 amostras |

A configuração completa encontra-se disponível na página [Implementation and Configuration](https://github.com/Mariapeixoto12/SDR-project/wiki/Final-Receiver-Implementation).

### Execução do circuito

1. Abrir o ficheiro `final_version/week8_final_pluto.grc` no GNU Radio.
2. Configurar o URI do ADALM-Pluto e a frequência central.
3. Gerar o código Python (F5).
4. Executar o circuito (F6).
5. Selecionar o equalizador pretendido.
6. Terminar normalmente a execução.

Os resultados são automaticamente guardados em ficheiros CSV na pasta `final_version/results/`.

### Geração dos resultados e gráficos

A partir da pasta principal do projeto, executar:

```bash
python final_version/analyze_results.py
```

Por defeito, é analisado o ficheiro CSV mais recente.

Para analisar um ficheiro específico:

```bash
python final_version/analyze_results.py caminho_do_ficheiro.csv
```

Caso as bibliotecas necessárias não estejam instaladas:

```bash
python -m pip install numpy pandas matplotlib
```

O script gera gráficos relativos ao SNR, CFO, número acumulado de tramas válidas, modulações e tipos e subtipos MAC, bem como um resumo estatístico dos resultados.

## Documentação

A fundamentação teórica, a implementação dos circuitos, os procedimentos experimentais e a análise detalhada dos resultados encontram-se disponíveis na documentação do projeto.

**[Consultar a documentação completa](https://github.com/Mariapeixoto12/SDR-project/wiki)**

## Referências

- B. Bloessl, M. Segata, C. Sommer e F. Dressler, [An IEEE 802.11a/g/p OFDM Receiver for GNU Radio](https://doi.org/10.1145/2491246.2491248), 2013.
- [GNU Radio](https://www.gnuradio.org/)
- [gr-ieee802-11](https://github.com/bastibl/gr-ieee802-11)
- [ADALM-Pluto](https://www.analog.com/en/resources/evaluation-hardware-and-software/evaluation-boards-kits/adalm-pluto.html)
