# Equalizer Fading Comparison

## Objetivo

Avaliar o comportamento dos equalizadores LS, LMS,
COMB e STA perante um canal cuja resposta varia
ao longo do tempo.

Nas experiências anteriores, utilizámos um canal
AWGN e um canal com multipercurso estático, não
tendo observado diferenças significativas no
número de tramas válidas.

Pretendemos agora explorar a capacidade dos
equalizadores adaptativos para acompanhar
variações temporais da resposta do canal.

## Alterações ao circuito

Partimos do circuito equalizer_multipath_comparison.grc
e acrescentámos um bloco Fading Model entre o
Throttle e o Channel Model.

A cadeia de processamento passou a ser constituída por:

File Source -> Throttle -> Fading Model ->
Channel Model -> Recetor OFDM

Alterámos também os taps do Channel Model para [1.0],
retirando o multipercurso estático utilizado na
experiência anterior.

Desta forma, pretendemos estudar o efeito do fading
em conjunto com o ruído AWGN.

## Configuração do Fading Model

| Parâmetro | Valor |
|---|---|
| Number of Sinusoids | 8 |
| Normalized Max Doppler | 1000.0/samp_rate |
| Doppler | 1000 Hz |
| LOS Model | False |
| Modelo | Rayleigh |
| K Factor | 4.0 |
| Seed | 42 |

Como o parâmetro LOS está desativado, utilizamos
um modelo Rayleigh, não sendo o K Factor relevante
nesta configuração.

Considerando a frequência de amostragem de 20 MS/s,
o Doppler normalizado é dado por:

$$
f_DT_s = \frac{1000}{20 \times 10^6}
= 5 \times 10^{-5}
$$

O valor de Doppler foi escolhido para criar uma
condição de teste exigente, não representando
necessariamente um cenário Wi-Fi doméstico.

## Configuração do Channel Model

| Parâmetro | Valor |
|---|---|
| Noise Voltage | 0.1 |
| Frequency Offset | 0 |
| Epsilon | 1 |
| Taps | [1.0] |
| Seed | 42 |

Mantivemos o sinal de referência e os restantes
parâmetros do recetor utilizados nas experiências
anteriores.

## Resultados experimentais

| Equalizador | Tramas válidas | SNR médio (dB) | CFO médio (Hz) | CFO absoluto médio (Hz) | Tempo (s) |
|---|---:|---:|---:|---:|---:|
| LS | 22 | 17.97 | 192.73 | 886.84 | 4.83 |
| LMS | 22 | 17.97 | 192.73 | 886.84 | 4.83 |
| COMB | 22 | 42.00 | 192.73 | 886.84 | 4.83 |
| STA | 22 | 17.97 | 192.73 | 886.84 | 4.83 |

## Comparação com as experiências anteriores

Utilizando o LS e Noise Voltage de 0.1,
obtivemos os seguintes resultados:

| Canal | Tramas válidas | SNR médio (dB) | CFO absoluto médio (Hz) |
|---|---:|---:|---:|
| AWGN | 23 | 20.54 | 574.08 |
| AWGN + Multipercurso estático | 23 | 20.71 | 640.55 |
| AWGN + Fading | 22 | 17.97 | 886.84 |

Com a introdução de fading, observámos uma
redução de uma trama válida relativamente aos
ensaios anteriores.

Observámos também uma diminuição do SNR estimado
e um aumento do CFO absoluto médio.

## Verificação do algoritmo de equalização

Como os quatro equalizadores apresentaram
resultados semelhantes, verificámos o código
Python gerado pelo GNU Radio.

Na última configuração, utilizando STA, observámos:

```python
self.ieee802_11_frame_equalizer_0 = ieee802_11.frame_equalizer(
    ieee802_11.STA, 2437000000, samp_rate, False, False
)