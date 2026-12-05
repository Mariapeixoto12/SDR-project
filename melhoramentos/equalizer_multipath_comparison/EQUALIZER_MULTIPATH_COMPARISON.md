# Equalizer Multipath Comparison

## Objetivo

Avaliar o comportamento dos equalizadores LS, LMS,
COMB e STA na presença de multipercurso.

Na experiência anterior, os quatro equalizadores
apresentaram resultados semelhantes quando submetidos
a diferentes níveis de ruído AWGN.

Nesta experiência, pretendemos introduzir uma resposta
de canal dependente da frequência, de forma a avaliar
a capacidade dos equalizadores para compensar esta
distorção.

## Alterações ao circuito

Partimos do circuito equalizer_noise_comparison.grc
e alterámos os taps do bloco Channel Model de:

[1.0]

para:

[1.0, 0, 0.5]

Esta configuração representa um sinal direto e uma
réplica atrasada com metade da amplitude.

A resposta impulsional do canal é dada por:

$$
h[n] = \delta[n] + 0.5\delta[n-2]
$$

Considerando uma frequência de amostragem de 20 MS/s,
o período de amostragem é dado por:

$$
T_s = \frac{1}{20 \times 10^6} = 50\,ns
$$

Assim, o atraso de duas amostras corresponde a:

$$
\tau = 2T_s = 100\,ns
$$

A resposta em frequência do canal é dada por:

$$
H(e^{j\omega}) = 1 + 0.5e^{-j2\omega}
$$

Desta forma, as diferentes subportadoras OFDM podem
sofrer diferentes alterações de amplitude e fase.

## Configuração experimental

| Parâmetro | Valor |
|---|---|
| Sinal | week5_referencia.bin |
| Sample Rate | 20 MS/s |
| Playback Rate | 10000 |
| Modulação | BPSK |
| Noise Voltage | 0.1 |
| Frequency Offset | 0 |
| Epsilon | 1 |
| Taps | [1.0, 0, 0.5] |
| Seed | 42 |
| NWin | 48 |
| Threshold | 0.8 |
| Min Plateau | 16 |
| Sync Length | 320 |

Mantivemos os restantes parâmetros do recetor
constantes, alterando apenas o algoritmo de
equalização entre cada execução.

## Experiência 3 - Multipercurso estático

| Equalizador | Tramas válidas | SNR médio (dB) | CFO médio (Hz) | CFO absoluto médio (Hz) | Tempo (s) | Tramas/s |
|---|---:|---:|---:|---:|---:|---:|
| LS | 23 | 20.71 | -65.61 | 640.55 | 4.83 | 4.76 |
| LMS | 23 | 20.71 | -65.61 | 640.55 | 4.83 | 4.76 |
| COMB | 23 | 42.00 | -65.61 | 640.55 | 4.84 | 4.75 |
| STA | 23 | 20.71 | -65.61 | 640.55 | 4.83 | 4.76 |

## Comparação com a experiência anterior

Utilizando o mesmo valor de Noise Voltage de 0.1
e o equalizador LS, obtivemos:

| Métrica | AWGN | AWGN + Multipercurso |
|---|---:|---:|
| Tramas válidas | 23 | 23 |
| SNR médio (dB) | 20.54 | 20.71 |
| CFO médio (Hz) | -54.58 | -65.61 |
| CFO absoluto médio (Hz) | 574.08 | 640.55 |

A introdução de multipercurso não provocou uma
redução do número de tramas válidas neste ensaio.

## Análise dos resultados

### Número de tramas válidas

Os quatro equalizadores conseguiram descodificar
23 tramas BPSK válidas.

Apesar de termos introduzido uma distorção
dependente da frequência, a resposta do canal
manteve-se constante ao longo da transmissão.

Para além disso, o atraso introduzido pelo
multipercurso é inferior à duração do prefixo
cíclico dos símbolos OFDM.

O prefixo cíclico é constituído por 16 amostras,
correspondendo a:

$$
T_{CP} = 16 \times 50\,ns = 800\,ns
$$

Como o atraso introduzido é de apenas 100 ns,
encontra-se dentro da duração do prefixo cíclico.

Assim, em condições de sincronização adequadas,
o LS consegue utilizar a estimativa inicial do
canal, obtida através das sequências de treino,
para compensar a resposta de um canal estático.

A atualização da estimativa realizada pelos
equalizadores adaptativos não se traduziu num
aumento do número de tramas válidas neste cenário.

### SNR

Os equalizadores LS, LMS e STA apresentaram um
SNR médio de 20.71 dB.

O COMB voltou a apresentar um valor de 42 dB,
tal como observado nas experiências anteriores.

Por esta razão, o SNR apresentado pelo COMB não
foi utilizado como medida comparativa do
desempenho dos algoritmos.

### CFO

Apesar de não termos introduzido um desvio de
frequência adicional, observámos um aumento do
CFO absoluto médio de 574.08 Hz para 640.55 Hz.

Esta diferença poderá estar relacionada com o
efeito do multipercurso e do ruído sobre a
estimação do desvio de frequência.

Não representa necessariamente um desvio real
da frequência da portadora.

## Limitações

Nesta experiência utilizámos apenas uma configuração
de multipercurso, uma única seed e uma gravação
constituída por tramas BPSK de comprimento reduzido.

Assim, não podemos generalizar os resultados para
outros canais ou modulações.

Para além disso, como o Channel Model está colocado
antes da sincronização, os resultados representam
o desempenho global do recetor e não exclusivamente
o desempenho do equalizador.

## Conclusão

A introdução de multipercurso estático não permitiu
distinguir o desempenho dos quatro equalizadores
em termos do número de tramas válidas.

Uma possível explicação está relacionada com o facto
de a resposta do canal permanecer constante durante
a transmissão, permitindo que a estimativa inicial
obtida pelo LS continue a ser adequada.

Na próxima experiência, pretendemos introduzir
um Fading Model para estudar o comportamento
dos equalizadores perante um canal variável
ao longo do tempo.