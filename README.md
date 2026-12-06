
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
- [Documentação do recetor](final_version/README.md)
- [Resultados experimentais](final_version/RESULTS.md)

## Desenvolvimento Semanal

| Semana | Etapa de desenvolvimento | Documentação |
|---|---|---|
| Semana 1 | Deteção de tramas e autocorrelação | [Aceder](week1/) |
| Semana 2 | Sincronização do preâmbulo curto | [Aceder](week2/) |
| Semana 3 | Sincronização do preâmbulo longo | [Aceder](week3/) |
| Semana 4 | Desmodulação OFDM e FFT | [Aceder](week4/) |
| Semana 5 | Equalização do canal | [Aceder](week5/) |
| Semana 6 | Processamento do campo SIGNAL | [Aceder](week6/) |
| Semana 7 | Descodificação de tramas MAC | [Aceder](week7/) |
| Semana 8 | Interoperabilidade com o ADALM-Pluto | [Aceder](week8/) |

## Melhoramentos do Recetor

| Melhoramento | Documentação |
|---|---|
| Geração controlada de tramas e melhoria da sincronização | [Aceder](melhoramentos/frame_size_modulation/) |
| Avaliação do desempenho dos equalizadores | [Aceder](melhoramentos/equalizer_analysis/) |
| Adaptação do limite de encaminhamento de amostras | [Aceder](melhoramentos/dynamic_frame/) |
| Seleção do equalizador durante a execução | [Aceder](melhoramentos/interactive_receiver/) |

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

Identificar o canal utilizado e selecionar a frequência central correspondente, de acordo com a tabela seguinte, relativa à banda de 2,4 GHz.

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

### Geração de resultados e gráficos

A partir da pasta principal do projeto, executar:

```bash
python week8/optimized/analyze_results.py
```

Caso as bibliotecas necessárias não estejam instaladas, executar:

```bash
python -m pip install pandas matplotlib
```

## Referências

- B. Bloessl, M. Segata, C. Sommer e F. Dressler, [An IEEE 802.11a/g/p OFDM Receiver for GNU Radio](https://doi.org/10.1145/2491246.2491248), 2013.
- [GNU Radio](https://www.gnuradio.org/)
- [gr-ieee802-11](https://github.com/bastibl/gr-ieee802-11)
- [ADALM-Pluto](https://www.analog.com/en/resources/evaluation-hardware-and-software/evaluation-boards-kits/adalm-pluto.html)
