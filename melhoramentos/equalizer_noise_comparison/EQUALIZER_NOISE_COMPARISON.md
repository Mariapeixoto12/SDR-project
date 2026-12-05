# Equalizer Noise Comparison

## Objetivo

Avaliar o comportamento dos equalizadores LS, LMS,
COMB e STA na presença de ruído aditivo branco
gaussiano (AWGN).

Ao contrário dos testes realizados pelo ar na Week 8,
pretendemos garantir que os diferentes algoritmos
são avaliados utilizando o mesmo sinal de referência
e condições de canal controladas.

## Alterações ao circuito

Partimos do circuito equalizer_comparison.grc e
acrescentámos um bloco Channel Model entre o Throttle
e a cadeia de deteção e sincronização.

Todos os ramos do recetor passaram a receber o sinal
à saída deste bloco, garantindo que a autocorrelação,
a sincronização e a descodificação são realizadas
sobre o mesmo sinal perturbado.

## Configuração experimental

| Parâmetro | Valor |
|---|---|
| Sinal | week5_referencia.bin |
| Sample Rate | 20 MS/s |
| Playback Rate | 10000 |
| Modulação | BPSK |
| Noise Voltage | Variável |
| Frequency Offset | 0 |
| Epsilon | 1 |
| Taps | [1.0] |
| Seed | 42 |
| Block Tag Propagation | No |

Mantivemos os restantes parâmetros do recetor
constantes durante as experiências.

A utilização de uma seed fixa teve como objetivo
aplicar a mesma realização de ruído aos diferentes
equalizadores para cada nível de Noise Voltage.

Como os taps foram definidos como [1.0], não
introduzimos multipercurso nesta experiência.

## Resultados - LS

| Noise Voltage | Tramas válidas | SNR médio (dB) | CFO absoluto médio (Hz) | Tempo (s) |
|---:|---:|---:|---:|---:|
| 0.01 | 23 | 40.51 | 57.54 | 4.83 |
| 0.05 | 23 | 26.54 | 287.37 | 4.83 |
| 0.10 | 23 | 20.54 | 574.08 | 4.83 |
| 0.20 | 23 | 14.59 | 1144.01 | 4.83 |
| 0.30 | 23 | 11.16 | 1694.59 | 4.81 |
| 0.50 | 21 | 7.09 | 2983.12 | 4.83 |
| 0.55 | 12 | 6.39 | 3683.24 | 4.83 |
| 0.60 | 3 | 5.82 | 2974.33 | 4.81 |
| 0.65 | 1 | 4.66 | 2465.24 | 4.83 |
| 0.70 | 0 | N/A | N/A | 4.83 |
| 1.00 | 0 | N/A | N/A | 4.83 |

## Resultados - LMS

| Noise Voltage | Tramas válidas | SNR médio (dB) | CFO absoluto médio (Hz) | Tempo (s) |
|---:|---:|---:|---:|---:|
| 0.01 | 23 | 40.51 | 57.54 | 4.83 |
| 0.05 | 23 | 26.54 | 287.37 | 4.83 |
| 0.10 | 23 | 20.54 | 574.08 | 4.83 |
| 0.20 | 23 | 14.59 | 1144.01 | 4.83 |
| 0.30 | 23 | 11.16 | 1694.59 | 4.83 |
| 0.50 | 21 | 7.09 | 2983.12 | 4.81 |
| 0.55 | 12 | 6.39 | 3683.24 | 4.83 |
| 0.60 | 3 | 5.82 | 2974.33 | 4.83 |
| 0.65 | 1 | 4.66 | 2465.24 | 4.81 |
| 0.70 | 0 | N/A | N/A | 4.83 |
| 1.00 | 0 | N/A | N/A | 4.81 |

## Resultados - COMB

Como os resultados do LS e LMS foram idênticos,
decidimos reduzir o número de níveis de ruído
testados com os restantes equalizadores.

| Noise Voltage | Tramas válidas | SNR médio (dB) | CFO absoluto médio (Hz) | Tempo (s) |
|---:|---:|---:|---:|---:|
| 0.01 | 23 | 42.00 | 57.54 | 4.83 |
| 0.30 | 23 | 42.00 | 1694.59 | 4.83 |
| 0.50 | 21 | 42.00 | 2983.12 | 4.83 |
| 0.55 | 12 | 42.00 | 3683.24 | 4.83 |
| 0.60 | 3 | 42.00 | 2974.33 | 4.83 |

## Resultados - STA

| Noise Voltage | Tramas válidas | SNR médio (dB) | CFO absoluto médio (Hz) | Tempo (s) |
|---:|---:|---:|---:|---:|
| 0.01 | 23 | 40.51 | 57.54 | 4.83 |
| 0.55 | 12 | 6.39 | 3683.24 | 4.83 |
| 0.60 | 3 | 5.82 | 2974.33 | 4.83 |

## Comparação geral

A seguinte tabela apresenta o número de tramas
válidas obtidas para cada configuração.

| Noise Voltage | LS | LMS | COMB | STA |
|---:|---:|---:|---:|---:|
| 0.01 | 23 | 23 | 23 | 23 |
| 0.05 | 23 | 23 | - | - |
| 0.10 | 23 | 23 | - | - |
| 0.20 | 23 | 23 | - | - |
| 0.30 | 23 | 23 | 23 | - |
| 0.50 | 21 | 21 | 21 | - |
| 0.55 | 12 | 12 | 12 | 12 |
| 0.60 | 3 | 3 | 3 | 3 |
| 0.65 | 1 | 1 | - | - |
| 0.70 | 0 | 0 | - | - |
| 1.00 | 0 | 0 | - | - |

Os valores representados por "-" correspondem a
configurações que não foram testadas.

## Análise dos resultados

### Número de tramas válidas

Os equalizadores apresentaram o mesmo número de
tramas válidas nos níveis de ruído comuns.

Com o LS e o LMS, observámos uma degradação mais
acentuada entre os valores de Noise Voltage de
0.50 e 0.70.

O número de tramas válidas diminuiu de 21 para 12
quando aumentámos o Noise Voltage de 0.50 para 0.55,
e posteriormente para 3 com Noise Voltage de 0.60.

A partir de 0.70, não foram descodificadas tramas
válidas nos ensaios realizados com LS e LMS.

### Evolução do SNR

Observámos uma diminuição do SNR estimado à medida
que aumentámos a amplitude do ruído.

Ao duplicarmos o Noise Voltage de 0.10 para 0.20,
o SNR médio diminuiu de 20.54 dB para 14.59 dB,
uma redução de aproximadamente 6 dB, coerente com
o aumento da potência do ruído.

O COMB apresentou sistematicamente um valor de
42 dB, independentemente do nível de ruído.

Por esta razão, não utilizámos o SNR reportado pelo
COMB como medida comparativa do desempenho.

### Evolução do CFO

Apesar de não termos introduzido um desvio de
frequência adicional, observámos um aumento do
CFO absoluto médio com o aumento do ruído.

Este comportamento está associado ao efeito do
ruído sobre a estimação do desvio de frequência.

Para níveis elevados de ruído, esta métrica deve
ser interpretada com cuidado, uma vez que é calculada
apenas a partir das tramas descodificadas com sucesso.

## Limitações da experiência

O número de tramas válidas obtido com ruído reduzido
foi superior ao observado na experiência sem ruído
adicional.

Este resultado poderá estar relacionado com o
comportamento da deteção e sincronização ou com
a variabilidade do processamento.

Não podemos concluir que a introdução de ruído
melhora o desempenho do recetor.

Para além disso, o ruído foi introduzido antes
da cadeia de sincronização, pelo que a perda de
tramas não pode ser atribuída exclusivamente
ao equalizador.

Como não conhecemos o número total de tramas
transmitidas na gravação, não calculámos o PDR.

Os resultados encontram-se também limitados a uma
única gravação BPSK e a uma única seed.

## Conclusão

Nesta experiência não observámos vantagens de
nenhum dos quatro equalizadores relativamente
aos restantes, em termos do número de tramas válidas.

Como o canal utilizado não introduz multipercurso
nem variações temporais da sua resposta, decidimos
explorar condições de canal mais complexas nas
experiências seguintes.