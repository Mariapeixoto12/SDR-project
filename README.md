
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
- [Comparação com ficheiro e captura em direto no Wireshark](week8/comparacao/README.md)

## Desenvolvimento Semanal

| Semana | Etapa de desenvolvimento | Código-fonte | Documentação |
|---|---|---|---|
| Semana 1 | Deteção de tramas e autocorrelação | [Código](week1/) | [Wiki 1](https://github.com/Mariapeixoto12/SDR-project/wiki/Week-1-%E2%80%90-Frame-Detection) |
| Semana 2 | Sincronização do preâmbulo curto | [Código](week2/) | [Wiki 2](https://github.com/Mariapeixoto12/SDR-project/wiki/Week-2) |
| Semana 3 | Sincronização do preâmbulo longo | [Código](week3/) | [Wiki 3](https://github.com/Mariapeixoto12/SDR-project/wiki/Week-3) |
| Semana 4 | Desmodulação OFDM e FFT | [Código](week4/) | [Wiki 4](https://github.com/Mariapeixoto12/SDR-project/wiki/Week-4) |
| Semana 5 | Equalização do canal | [Código](week5/) | [Wiki 5](https://github.com/Mariapeixoto12/SDR-project/wiki/Week-5) |
| Semana 6 | Processamento do campo SIGNAL | [Código](week6/) | [Wiki 6](https://github.com/Mariapeixoto12/SDR-project/wiki/Week-6) |
| Semana 7 | Descodificação de tramas MAC | [Código](week7/) | [Wiki 7](https://github.com/Mariapeixoto12/SDR-project/wiki/Week-7) |
| Semana 8 | Interoperabilidade com o ADALM-Pluto | [Código](week8/) | [Wiki 8](https://github.com/Mariapeixoto12/SDR-project/wiki/Week-8) |

Nas Weeks 1 a 4 usámos a gravação fornecida na aula, `Sample1_20MHz_Channel36.bin`. Para repetir esses ensaios, colocar o ficheiro em `recordings/` na raiz do projeto e executar cada circuito ou Python a partir da pasta da respetiva semana. A referência usada nas Weeks 5 e 6 está incluída em [week5/](week5/).

## Melhoramentos do Recetor

| Melhoramento | Código-fonte | Documentação |
|---|---|---|
| Controlled Frame Generation and Synchronization Reliability | [Código](enhancements/frame_generation_sync/) | [Wiki](https://github.com/Mariapeixoto12/SDR-project/wiki/Controlled-Frame-Generation-and-Synchronization-Reliability) |
| Channel Equalization Performance | [Código](enhancements/equalizer_performance/) | [Wiki](https://github.com/Mariapeixoto12/SDR-project/wiki/Channel-Equalization-Performance) |
| Adaptive Frame Length Processing - Experimental Study | [Código](enhancements/adaptive_frame_length/) | [Wiki](https://github.com/Mariapeixoto12/SDR-project/wiki/Adaptive-Frame-Length-Processing) |
| PDR em função do SNR | [Circuito e gravações](enhancements/pdr_analysis/) | [Medições e gráficos](enhancements/pdr_analysis/README.md) |
| Runtime Equalizer Selection | [Código](enhancements/interactive_receiver/) | [Wiki](https://github.com/Mariapeixoto12/SDR-project/wiki/Runtime-Equalizer-Selection) |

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
