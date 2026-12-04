# Week 8 - Interoperability

## Objetivo

Nesta semana, partimos do circuito desenvolvido na Week 7 Upgraded e adaptámos o recetor para receber sinais Wi-Fi pelo ar, utilizando o ADALM-Pluto.

Esta experiência teve como base a secção 3 (Interoperability) do artigo de Bloessl et al.

Após a validação da receção pelo ar, procurámos também melhorar o MAC Frame Counter, de forma a obter mais informações sobre as tramas recebidas e facilitar a análise dos resultados.

## Alterações ao circuito

Para realizar a receção pelo ar, efetuámos as seguintes alterações:

- Substituição do File Source pelo PlutoSDR Source.
- Desativação do Throttle, uma vez que a aquisição passa a ser controlada pelo hardware.
- Configuração da frequência de amostragem para 20 MS/s.
- Atualização da frequência central e da largura de banda utilizadas pelo recetor.
- Desativação dos ramos de visualização utilizados nas experiências anteriores com amostras gravadas.
- Manutenção do MAC Frame Counter desenvolvido na Week 7.

Nesta primeira etapa, a restante cadeia de processamento OFDM foi mantida.

O circuito inicial encontra-se em [week8_upgrated.grc](week8_upgrated.grc). A versão otimizada encontra-se em [week8_optimized.grc](week8_optimized.grc), com o ID `WEEK8_OPTIMIZED`, distinto do ID da versão inicial.

![Circuito da Week 8](../prints/week8/pluto_flowgraph.png)

*Figura 1 - Circuito adaptado para a receção pelo ar.*

## Ligação ao ADALM-Pluto

A comunicação entre o ADALM-Pluto e o computador é realizada através de USB.

Como o endereço USB pode variar entre dispositivos ou após uma nova ligação, podemos identificar o endereço através do seguinte comando no Radioconda Prompt:

```bash
iio_info -s
```

O endereço apresentado (`usb:x.x.x`) deve ser colocado no campo `IIO context URI` do bloco PlutoSDR Source.

Antes de executar o circuito, devemos também confirmar o canal da rede Wi-Fi e atualizar a frequência central no PlutoSDR Source e no WiFi Frame Equalizer, caso necessário.

## Configuração experimental

Para testar o recetor, utilizámos o hotspot de um telemóvel Redmi Note 12, ao qual ligámos o computador.

Através do seguinte comando no terminal:

```powershell
netsh wlan show interfaces
```

identificámos que a rede utilizava a norma IEEE 802.11n e o canal 6 da banda de 2.4 GHz, correspondente a uma frequência central de 2.437 GHz.

![Configuração da rede Wi-Fi](../prints/week8/hotspot_configuration.png)

*Figura 2 - Identificação dos parâmetros da rede Wi-Fi.*

Com base nesta informação, configurámos o PlutoSDR Source e o WiFi Frame Equalizer.

| Parâmetro | Valor inicial |
|---|---|
| LO Frequency | 2437 MHz |
| Sample Rate | 20 MS/s |
| RF Bandwidth configurada | 20 MHz |
| Buffer Size | 32768 |
| NWin | 48 |
| Threshold | 0.8 |
| Min Plateau | 16 |
| Sync Length | 320 |
| Delay | 320 |
| Equalization Algorithm | LS |

Apesar de a rede utilizar IEEE 802.11n, as tramas descodificadas pelo nosso recetor são compatíveis com o formato OFDM legacy.

## Resultados

Ao executar o circuito, conseguimos receber e descodificar tramas Wi-Fi reais.

O bloco WiFi Parse MAC permitiu interpretar os campos do cabeçalho MAC, enquanto o Message Debug apresentou no terminal diferentes informações sobre as tramas recebidas, como o tipo, o subtipo, o SNR estimado, a codificação e o desvio de frequência.

### Block ACK

![Block ACK](../prints/week8/block_ack.png)

*Figura 3 - Receção e descodificação de uma trama Block ACK.*

Na Figura 3, é possível identificar uma trama do tipo Control e do subtipo Block ACK.

Uma trama Block ACK (Block Acknowledgement) permite confirmar a receção de várias tramas através de uma única mensagem de confirmação.

Neste caso, foi obtido um SNR estimado de 30.23 dB e um desvio de frequência de aproximadamente -8000.23 Hz.

### QoS Null

![QoS Null](../prints/week8/Qos_null.png)

*Figura 4 - Receção e descodificação de uma trama QoS Null.*

Na Figura 4, é possível identificar uma trama do tipo Data e do subtipo QoS Null.

Apesar de pertencer à categoria Data, uma trama QoS Null não transporta dados de aplicações, podendo ser utilizada para sinalizar informações relacionadas com a gestão da comunicação e a poupança de energia.

Neste caso, foi obtido um SNR estimado de 16.65 dB e um desvio de frequência de aproximadamente -8824.82 Hz.

Durante os testes, o MAC Frame Counter continuou a registar novas tramas válidas, tendo atingido oito tramas numa das execuções.

A execução foi interrompida manualmente, pelo que este valor corresponde apenas ao número de tramas recebidas até ao momento da interrupção e não ao limite de receção do circuito.

---

## Melhoramento do MAC Frame Counter

Após a validação inicial da receção pelo ar, decidimos acrescentar algumas funcionalidades ao Embedded Python Block desenvolvido na Week 7.

Até então, este bloco apenas contabilizava o número de tramas válidas recebidas. Para conseguirmos avaliar melhor o desempenho do recetor, passámos a extrair e analisar outras informações disponibilizadas pelo WiFi Decode MAC.

Estas alterações foram realizadas durante a etapa de otimização do recetor.

### Medição do tempo e taxa de receção

Começámos por acrescentar a medição automática do tempo de execução através da função `time.monotonic()`.

A partir do tempo decorrido e do número de tramas válidas, conseguimos calcular a taxa média de receção:

$$
R = \frac{N_{valid}}{T}
$$

Esta métrica corresponde ao número médio de tramas válidas recebidas por segundo.

![Medição do tempo](../prints/week8/mac_counter_time.png)

*Figura 5 - Medição do tempo de execução e da taxa de receção.*

### Extração do SNR e CFO

Em vez de consultarmos individualmente as informações apresentadas pelo Message Debug, passámos a extrair os valores de SNR e CFO diretamente dos metadados das tramas recebidas.

Acrescentámos o cálculo das seguintes estatísticas:

- SNR médio.
- CFO médio.
- CFO absoluto médio.
- Número de valores válidos de SNR e CFO.

O cálculo do CFO absoluto médio foi introduzido porque os desvios de frequência positivos e negativos podem cancelar-se no cálculo da média.

$$
\overline{|CFO|} =
\frac{1}{N}\sum_{i=1}^{N}|CFO_i|
$$

![Estatísticas de SNR e CFO](../prints/week8/mac_counter_statistics.png)

*Figura 6 - Apresentação das estatísticas de SNR e CFO.*

Esta alteração está relacionada com uma das limitações identificadas pelos autores do artigo, nomeadamente a ausência de registo do SNR para avaliar o desempenho do recetor.

A estimação do SNR já se encontra implementada no módulo utilizado, pelo que a nossa contribuição consistiu na recolha e análise automática destes valores.

### Identificação da modulação

Através do campo `encoding` dos metadados, conseguimos identificar a modulação, a taxa de codificação e o débito binário nominal de cada trama.

| Encoding | Modulação | Coding Rate | Data Rate |
|---|---|---|---|
| 0 | BPSK | 1/2 | 6 Mbps |
| 1 | BPSK | 3/4 | 9 Mbps |
| 2 | QPSK | 1/2 | 12 Mbps |
| 3 | QPSK | 3/4 | 18 Mbps |
| 4 | 16-QAM | 1/2 | 24 Mbps |
| 5 | 16-QAM | 3/4 | 36 Mbps |
| 6 | 64-QAM | 2/3 | 48 Mbps |
| 7 | 64-QAM | 3/4 | 54 Mbps |

Inicialmente, o programa não estava a interpretar corretamente o campo `encoding`, apresentando a modulação como `Unknown`.

Após a revisão da conversão dos tipos de dados PMT, conseguimos identificar corretamente estas informações.

![Identificação da modulação](../prints/week8/mac_counter_modulation.png)

*Figura 7 - Identificação automática da modulação BPSK.*

Acrescentámos também um contador para cada modulação, tendo sido possível identificar inicialmente tramas BPSK e 16-QAM e, em ensaios posteriores, também QPSK.

### Identificação dos tipos de tramas MAC

Para além dos metadados, passámos a interpretar diretamente os bytes da trama descodificada.

O tipo e o subtipo da trama podem ser identificados através dos bits do primeiro byte do campo Frame Control.

| Bits | Campo |
|---|---|
| 0-1 | Protocol Version |
| 2-3 | Type |
| 4-7 | Subtype |

Para extrair estes campos, utilizámos as seguintes operações:

```python
frame_type = (frame[0] >> 2) & 0x03
frame_subtype = (frame[0] >> 4) & 0x0F
```

Criámos também contadores independentes para cada tipo e subtipo de trama.

![Identificação dos tipos MAC](../prints/week8/mac_counter_frame_types.png)

*Figura 8 - Identificação automática de tramas QoS Null e ACK.*

Desta forma, conseguimos identificar e contabilizar diferentes tipos de tramas sem depender da informação apresentada pelo WiFi Parse MAC.

---

## Exportação automática dos resultados

Como a quantidade de informação apresentada no terminal começou a aumentar, decidimos implementar a exportação automática dos resultados para CSV.

Em cada execução, é criado um ficheiro na pasta `results`, identificado pelo equalizador utilizado e pela data e hora da experiência.

Cada linha do ficheiro contém as informações relativas a uma trama válida:

- Número da trama e tempo decorrido.
- SNR e CFO.
- Modulação, Coding Rate e Data Rate.
- Tipo e subtipo MAC.
- Comprimento da PDU descodificada, sem os quatro bytes do FCS.
- Equalizador utilizado.

Reduzimos também a frequência de impressão no terminal. Em vez de apresentar todas as estatísticas sempre que recebemos uma trama, passámos a apresentar resumos acumulados com um intervalo mínimo de cinco segundos, desencadeados pela chegada de novas tramas.

### Resultados experimentais

![Estatísticas acumuladas](../prints/week8/mac_counter_csv.png)

*Figura 9 - Estatísticas acumuladas após a implementação das novas funcionalidades.*

Durante esta experiência, utilizando o equalizador LMS, obtivemos os seguintes resultados:

| Métrica | Resultado |
|---|---|
| Tramas válidas | 4 |
| Tempo decorrido | 12.39 s |
| Taxa de receção | 0.32 tramas/s |
| SNR médio | 26.70 dB |
| CFO médio | 12482.72 Hz |
| CFO absoluto médio | 13876.63 Hz |

Das quatro tramas recebidas, três utilizaram BPSK e uma utilizou 16-QAM.

Relativamente aos subtipos, foram identificadas duas tramas QoS Null, uma ACK e uma Block ACK.

A exportação automática foi validada através da criação do seguinte ficheiro:

[Resultados experimentais - LMS](results/receiver_LMS_20261203_003156_019787.csv)

Foi também implementado um resumo final da execução, cuja apresentação ainda deverá ser validada.

### Resultados adicionais - receção pelo ar

Num ensaio realizado a 4 de dezembro de 2026, com resultados registados para o equalizador LMS, foram contabilizadas 5377 tramas válidas. A última trama foi registada 89.50 s após o início da execução.

| Modulação | Tramas válidas | Percentagem |
|---|---:|---:|
| BPSK | 1796 | 33.4% |
| QPSK | 1490 | 27.7% |
| 16-QAM | 2091 | 38.9% |
| 64-QAM | 0 | 0.0% |
| Total | 5377 | 100% |

Foram observados 19 comprimentos distintos de PDUs, entre 10 e 375 bytes, excluindo o FCS.

Estes resultados confirmam que o recetor já consegue descodificar tramas de diferentes comprimentos e utilizar diferentes modulações, sem recorrer ao encaminhamento dinâmico de amostras no Sync Short.

A ausência de tramas 64-QAM neste ensaio não demonstra que o recetor seja incapaz de as descodificar, uma vez que não conhecemos as modulações de todas as tramas transmitidas.

[Resultados do ensaio de 4 de dezembro](results/receiver_LMS_20261204_090634_021697.csv)

Como o tráfego transmitido não foi controlado, estes resultados não permitem determinar o PDR nem concluir que uma modulação ou configuração apresenta melhor desempenho do que outra.

## Análise automática dos resultados

Para facilitar a análise dos ficheiros CSV, desenvolvemos um programa Python independente do GNU Radio, denominado `analyze_results.py`.

Este programa permite gerar gráficos relativos à evolução do SNR e CFO, ao número de tramas válidas e à distribuição das modulações e dos tipos de tramas MAC.

Para executar o programa, é necessário instalar as seguintes bibliotecas:

```powershell
python -m pip install pandas matplotlib
```

A partir da pasta principal do projeto:

```powershell
python week8/analyze_results.py
```

Por defeito, o programa seleciona o ficheiro CSV mais recente.

A implementação encontra-se concluída, faltando validar a execução do programa e os gráficos gerados.

---

## Otimização do recetor

Na versão otimizada, substituímos os filtros FIR utilizados para calcular as somas de autocorrelação e potência por blocos Moving Average.

Introduzimos também uma normalização simétrica da autocorrelação, removemos operações redundantes e desativámos os ramos de visualização desnecessários.

Foram realizados testes com os equalizadores LS, LMS, COMB e STA e com diferentes tamanhos de buffer.

A configuração atualmente selecionada no circuito otimizado utiliza LMS e um buffer de 262144 amostras.

Como os testes pelo ar foram realizados com tráfego variável e na presença de overflows, esta seleção é provisória.

Para avaliar o efeito das alterações, será necessário comparar as configurações utilizando o mesmo sinal de referência e condições controladas.

## Overflows

Durante a execução, observámos a ocorrência de overflows, representados pela letra `O` no terminal do GNU Radio.

Estes indicam que o sistema não consegue acompanhar continuamente a aquisição das amostras, podendo ocorrer perda de informação.

Este problema pode estar associado a dois fatores:

- Limitações na transferência de amostras entre o ADALM-Pluto e o computador através da interface USB 2.0.
- Carga computacional associada ao processamento das amostras em tempo real.

Considerando a transferência de 16 bits por componente I e Q, uma frequência de amostragem de 20 MS/s corresponde a um débito de 80 MB/s, superior ao limite teórico de 60 MB/s da interface USB 2.0.

Apesar de termos reduzido a frequência de impressão no terminal, continuámos a observar overflows durante a execução.

No entanto, foi possível receber e descodificar diferentes tipos de tramas MAC válidas.

## Trabalho futuro

Uma vez validado o funcionamento do recetor pelo ar, pretendemos concentrar as próximas etapas na otimização e avaliação do seu desempenho.

Alguns dos pontos que pretendemos explorar são:

- Investigar possíveis soluções para reduzir os overflows.
- Comparar os diferentes algoritmos de equalização em condições controladas.
- Validar experimentalmente a modulação 64-QAM.
- Avaliar a receção de tramas longas e consecutivas em condições controladas.
- Avaliar o PDR em função do SNR.

O encaminhamento dinâmico das amostras permanece uma melhoria experimental, uma vez que o recetor atual já permite descodificar tramas de diferentes comprimentos.

Atualmente, não conseguimos calcular o PDR, uma vez que não conhecemos o número total de tramas transmitidas pelo hotspot.

## Conclusão

Foi possível adaptar o recetor desenvolvido nas semanas anteriores para a receção de sinais Wi-Fi pelo ar, demonstrando inicialmente a sua interoperabilidade com um dispositivo real através de tramas compatíveis com o formato OFDM legacy.

A identificação de diferentes tipos e comprimentos de tramas MAC e a descodificação de tramas BPSK, QPSK e 16-QAM permitiram verificar o funcionamento da cadeia de processamento.

A receção de 64-QAM permanece por validar.

O melhoramento do MAC Frame Counter permitiu automatizar a recolha de informações sobre as tramas recebidas e a exportação dos resultados para posterior análise.

Apesar da ocorrência de overflows, conseguimos validar o funcionamento do recetor pelo ar.

Numa próxima etapa, pretendemos avaliar quantitativamente o desempenho do recetor original e otimizado em condições controladas, tendo em consideração as limitações identificadas no artigo e durante os testes experimentais.

## Referência

- B. Bloessl, M. Segata, C. Sommer e F. Dressler, [An IEEE 802.11a/g/p OFDM Receiver for GNU Radio](https://doi.org/10.1145/2491246.2491248), 2013.
- Secção 3 - Interoperability.
- Secção 4 - Performance Measurements.
- [gr-ieee802-11](https://github.com/bastibl/gr-ieee802-11).

## Utilização de IA

O ChatGPT foi utilizado como apoio na resolução de problemas, desenvolvimento do código Python, interpretação dos resultados e organização da documentação.