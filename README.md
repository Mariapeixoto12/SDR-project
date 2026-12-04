# IEEE 802.11 OFDM Receiver

## Objetivo do projeto

Este projeto tem como objetivo estudar, implementar e avaliar um recetor OFDM compatível com IEEE 802.11a/g/p, utilizando GNU Radio e o módulo gr-ieee802-11.

O desenvolvimento foi realizado progressivamente, desde a deteção inicial das tramas até à descodificação do payload e à receção de sinais Wi-Fi reais utilizando o ADALM-Pluto.

O trabalho tem como base o artigo [An IEEE 802.11a/g/p OFDM Receiver for GNU Radio](https://doi.org/10.1145/2491246.2491248), de Bloessl et al.

## Week 1 - Deteção de tramas

O ficheiro [week1_frame_detection.grc](week1/week1_frame_detection.grc) lê amostras de uma gravação em banda base e calcula uma correlação normalizada com atraso de 16 amostras.

A investigação, a descrição do cálculo e os resultados estão em [WEEK1.md](week1/WEEK1.md).

### Preparação

1. Descompactar `Wifi_Project_Baseband_recordings.tar.gz` e guardar a gravação `Sample1_20MHz_Channel36.bin` no computador.
2. Abrir o ficheiro `.grc` no GNU Radio Companion 3.10, verificar o caminho configurado no File Source e executar com F6. As amostras são interpretadas como valores complexos, com 32 bits para cada componente I/Q.
3. A gravação é grande (aproximadamente 1,6 GB), pelo que não foi incluída no GitHub.

O File Source está configurado para utilizar um excerto da gravação. A variável `samp_rate` corresponde à frequência de amostragem de 20 MS/s, enquanto `playback_rate` controla a velocidade de reprodução do ficheiro.

Para experimentar diferentes janelas de autocorrelação, podemos alterar a variável `nwin` e executar novamente o circuito.

### Reproduzir a comparação

Com Python, NumPy e Matplotlib instalados, executar a partir da pasta principal do repositório:

```text
python experiments/compare_windows.py recordings/Sample1_20MHz_Channel36.bin
```

Este comando pressupõe que a gravação foi colocada na pasta `recordings`, na raiz do projeto.

O script gera o gráfico [compare_windows.png](experiments/compare_windows.png), permitindo comparar os resultados obtidos para diferentes valores de `NWin`.

## Week 2 - Sync Short

Nesta semana, acrescentámos o bloco **WiFi Sync Short** para detetar possíveis inícios de trama a partir da autocorrelação calculada na Week 1.

Testámos diferentes valores de **Threshold** e **Min Plateau**, observando as etiquetas `wifi_start` produzidas pelo bloco.

O circuito está disponível em [week2_sync_short.grc](week2/week2_sync_short.grc).

A montagem, os testes e os resultados encontram-se em [WEEK2.md](week2/WEEK2.md).

As capturas de ecrã estão na pasta [prints/week2](prints/week2/).

## Week 3 - Frequency Offset Correction

Nesta semana, acrescentámos o bloco **WiFi Sync Long** ao circuito da Week 2, para estudar a correção do desvio residual de frequência e o funcionamento da entrada atrasada.

Realizámos experiências com diferentes valores de **Sync Length** e **Delay**, comparando as etiquetas de sincronização e as amostras de saída.

O circuito está disponível em [week3_sync_long.grc](week3/week3_sync_long.grc).

A explicação, as experiências e os resultados encontram-se em [WEEK3.md](week3/WEEK3.md).

As capturas de ecrã estão na pasta [prints/week3](prints/week3/).

## Week 4 - Symbol Alignment

Nesta semana, estudámos o alinhamento dos símbolos OFDM e a remoção do prefixo cíclico pelo **WiFi Sync Long**.

Acrescentámos um **Stream to Vector** e uma **FFT de 64 pontos** para observar as subportadoras no domínio da frequência.

O circuito está disponível em [WEEK4.grc](week4/WEEK4.grc), e a explicação, as experiências e os resultados encontram-se em [WEEK4.md](week4/WEEK4.md).

As capturas de ecrã estão na pasta [prints/week4](prints/week4/).

## Week 5 - Correção de fase

Comparámos a estimativa de fase do WiFi Frame Equalizer com 0° e +20° de rotação introduzida depois da FFT.

A estimativa acompanhou a rotação e a constelação à saída ficou nas duas posições esperadas em BPSK.

O [fluxograma](week5/WEEK5.grc), o [sinal de referência](week5/week5_referencia.bin) e os [resultados](week5/RESULTADOS.md) estão na pasta `week5`.

As capturas de ecrã estão na pasta [prints/week5](prints/week5/).

## Week 6 - Equalização e campo SIGNAL

Estudámos a equalização e a leitura do campo SIGNAL, através do qual o recetor identifica o comprimento e a codificação da trama.

O [fluxograma](week6/WEEK6.grc) permite observar as etiquetas `encoding` e `frame bytes`.

A explicação e a verificação inicial estão em [RESULTADOS.md](week6/RESULTADOS.md).

As capturas de ecrã estão na pasta [prints/week6](prints/week6/).

## Week 7 - Descodificação do payload

Acrescentámos os blocos **WiFi Decode MAC**, **WiFi Parse MAC** e **Message Debug** para estudar a descodificação da trama, incluindo o deinterleaving, a descodificação convolucional, o descrambling e a verificação CRC.

Utilizando o sinal de referência da Week 5, conseguimos recuperar uma trama MAC válida e o payload original de dez caracteres `x`.

Posteriormente, acrescentámos um Embedded Python Block, denominado **MAC Frame Counter**, para contabilizar automaticamente as tramas que passaram a verificação CRC.

- [Circuito inicial](week7/WEEK7.grc)
- [Circuito melhorado](week7/week7upgrated.grc)
- [Documentação e resultados](week7/week7.md)
- [Capturas de ecrã](prints/week7/)

## Week 8 - Interoperability

Adaptámos o recetor desenvolvido nas semanas anteriores para receber e descodificar sinais Wi-Fi pelo ar, utilizando o ADALM-Pluto.

Substituímos o File Source pelo PlutoSDR Source, mantendo uma frequência de amostragem de 20 MS/s e configurando a frequência central de acordo com o canal Wi-Fi utilizado.

Melhorámos também o MAC Frame Counter, permitindo recolher automaticamente informações sobre:

- Número de tramas válidas.
- Taxa média de receção.
- SNR.
- CFO.
- Modulação e taxa de codificação.
- Débito binário nominal.
- Tipo e subtipo das tramas MAC.
- Comprimento das PDUs descodificadas.

Os resultados são exportados automaticamente para ficheiros CSV.

Validámos experimentalmente a receção de tramas com diferentes comprimentos e modulações BPSK, QPSK e 16-QAM.

Durante um dos ensaios, foram registadas 5377 tramas válidas, com 19 comprimentos distintos de PDUs, entre 10 e 375 bytes, excluindo o FCS.

Apesar da ocorrência de overflows durante a aquisição, conseguimos demonstrar a interoperabilidade do recetor com dispositivos Wi-Fi reais através de tramas compatíveis com o formato OFDM legacy.

- [Circuito inicial](week8/week8_upgrated.grc)
- [Circuito otimizado](week8/week8_optimized.grc)
- [Documentação e resultados](week8/WEEK8_UPGRADED.md)
- [Programa de análise dos resultados](week8/analyze_results.py)
- [Resultados experimentais](week8/results/)
- [Capturas de ecrã](prints/week8/)

## Otimização do recetor

Após a validação da receção pelo ar, realizámos algumas alterações com o objetivo de otimizar o processamento e melhorar a análise do desempenho do recetor.

As principais alterações realizadas foram:

- Substituição dos filtros FIR por Moving Average.
- Normalização simétrica da autocorrelação.
- Remoção de operações redundantes.
- Desativação de blocos de visualização desnecessários.
- Testes com os equalizadores LS, LMS, COMB e STA.
- Testes com diferentes tamanhos de buffer.
- Recolha automática de estatísticas experimentais.
- Exportação dos resultados para CSV.

A configuração atualmente selecionada no circuito otimizado utiliza o equalizador LMS e um buffer de 262144 amostras.

Uma vez que os testes pelo ar foram realizados com tráfego variável e na presença de overflows, será necessário comparar as diferentes configurações em condições controladas para determinar o impacto das otimizações.

O circuito otimizado e o respetivo código Python encontram-se disponíveis em:

- [week8_optimized.grc](week8/week8_optimized.grc)
- [WEEK8_OPTIMIZED.py](week8/WEEK8_OPTIMIZED.py)
- [WEEK8_OPTIMIZED_epy_block_0.py](week8/WEEK8_OPTIMIZED_epy_block_0.py)

## Análise automática dos resultados

Para facilitar a análise dos resultados experimentais, desenvolvemos um programa Python independente do GNU Radio.

O programa permite gerar gráficos relativos a:

- Evolução do SNR.
- Evolução do CFO.
- Evolução do CFO absoluto.
- Número acumulado de tramas válidas.
- Distribuição das modulações.
- Distribuição dos tipos e subtipos MAC.
- SNR por modulação.

Para instalar as bibliotecas necessárias:

```powershell
python -m pip install pandas matplotlib
```

Para executar o programa a partir da pasta principal do projeto:

```powershell
python week8/analyze_results.py
```

Por defeito, é selecionado o ficheiro CSV mais recente da pasta `week8/results`.

A implementação do programa encontra-se concluída, faltando validar a sua execução e os gráficos gerados.

## Ligação ao ADALM-Pluto

Para identificar o endereço do ADALM-Pluto, executar o seguinte comando no Radioconda Prompt:

```bash
iio_info -s
```

O endereço USB apresentado deve ser colocado no campo `IIO context URI` do bloco PlutoSDR Source.

Para identificar o canal Wi-Fi utilizado pelo computador, executar:

```powershell
netsh wlan show interfaces
```

A frequência central deve ser atualizada no PlutoSDR Source e no WiFi Frame Equalizer de acordo com o canal identificado.

## Melhoramentos experimentais

Desenvolvemos uma implementação experimental do Sync Short em Python, com o objetivo de estudar o encaminhamento das amostras e as limitações associadas ao comprimento das tramas.

Foram acrescentadas as seguintes funcionalidades:

- Contabilização das amostras recebidas, encaminhadas e descartadas.
- Contabilização das deteções de possíveis inícios de trama.
- Cálculo do número de símbolos OFDM a partir do campo SIGNAL.
- Cálculo do número nominal de amostras de cada trama.
- Comunicação por mensagens entre o Frame Length Calculator e o Custom Sync Short.

O encaminhamento dinâmico das amostras encontra-se ainda em estudo.

Os resultados experimentais da Week 8 demonstram que o recetor atual já permite descodificar tramas de diferentes comprimentos. Assim, esta investigação pretende avaliar possíveis melhorias na eficiência do processamento e na receção de tramas longas e consecutivas.

- [Circuito experimental](melhoramentos/dynamic_frame.grc)
- [Código Python](melhoramentos/dynamic_frame.py)
- [Resultados experimentais](melhoramentos/results/)

## Trabalho futuro

- Avaliar o desempenho do recetor original e otimizado em condições controladas.
- Comparar os equalizadores LS, LMS, COMB e STA utilizando o mesmo sinal de referência.
- Validar experimentalmente a modulação 64-QAM.
- Avaliar a receção de tramas longas e consecutivas.
- Avaliar o Packet Delivery Ratio (PDR) em função do SNR.
- Investigar possíveis soluções para reduzir os overflows.
- Validar a análise automática dos resultados experimentais.

## Referências

- B. Bloessl, M. Segata, C. Sommer e F. Dressler, [An IEEE 802.11a/g/p OFDM Receiver for GNU Radio](https://doi.org/10.1145/2491246.2491248), 2013.
- [GNU Radio](https://www.gnuradio.org/)
- [gr-ieee802-11](https://github.com/bastibl/gr-ieee802-11)
- [GNU Radio - Stream Tags](https://wiki.gnuradio.org/index.php/Stream_Tags)