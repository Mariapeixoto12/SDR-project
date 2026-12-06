
# Avaliação do desempenho dos equalizadores

## 1. Objetivo

O objetivo deste melhoramento consistiu em comparar o desempenho dos quatro algoritmos de equalização disponíveis no recetor IEEE 802.11 (LS, LMS, COMB e STA), considerando diferentes condições de canal:

- Sinal de referência, sem perturbações adicionais.
- Ruído AWGN.
- Multipath.
- Fading.
- Receção de sinais Wi-Fi reais através do ADALM-Pluto.

## 2. Abordagem experimental

Inicialmente, utilizámos a gravação BPSK de referência, gerada na Week 5.

Como os quatro equalizadores apresentaram resultados semelhantes em termos do número de tramas descodificadas, decidimos realizar novos testes com uma gravação controlada em 64-QAM 3/4, de forma a avaliar o comportamento dos algoritmos em condições mais exigentes.

A gravação utilizada contém 20 tramas, cada uma com um payload de 1500 bytes.

Utilizámos a gravação com padding obtida no melhoramento anterior:

- [Geração controlada de tramas e melhoria da sincronização](https://github.com/Mariapeixoto12/SDR-project/wiki/Controlled-Frame-Generation-and-Synchronization-Reliability)
- [Gravação 64-QAM utilizada](https://github.com/Mariapeixoto12/SDR-project/blob/main/enhancements/frame_generation_sync/64qam_1500bytes_padded.bin)

Nos testes controlados com 64-QAM, mantivemos a frequência de amostragem de 20 MHz, a normalização simétrica da autocorrelação e a implementação da sincronização através dos filtros FIR.

## 3. Modelos de canal

### AWGN

Introduzimos ruído através do bloco Channel Model, variando o parâmetro Noise Voltage para avaliar a capacidade de descodificação dos diferentes equalizadores na presença de ruído.

### Multipath

Para simular a propagação por múltiplos percursos, considerámos um percurso direto e uma réplica atrasada do sinal.

Os coeficientes do canal foram definidos por:

$$
h=[1,0,a]
$$

Em que `a` corresponde à amplitude da reflexão.

Considerando uma frequência de amostragem de 20 MHz, o atraso da réplica é dado por:

$$
\tau=\frac{2}{20\times10^6}=100\text{ ns}
$$

Durante os testes, variámos a amplitude da reflexão e o parâmetro Noise Voltage, permitindo avaliar o comportamento dos equalizadores na presença de multipath, com e sem ruído adicional.

### Fading

Para simular a variação temporal do canal, utilizámos um modelo de fading Rayleigh plano, com oito sinusoides.

A frequência de Doppler normalizada foi configurada através de:

$$
f_{DT_s}=\frac{f_D}{f_s}
$$

Nos testes controlados com 64-QAM, utilizámos os seguintes parâmetros:

| Parâmetro | Valor |
|---|---|
| Modelo | Rayleigh |
| Número de sinusoides | 8 |
| Frequência de amostragem | 20 MHz |
| Frequências de Doppler | 500, 1000 e 2000 Hz |
| Noise Voltage adicional | 0 |

Desta forma, procurámos avaliar a capacidade dos equalizadores de acompanhar as variações temporais do canal.

## 4. Critérios de avaliação

O principal parâmetro utilizado na comparação dos equalizadores foi o número de tramas MAC descodificadas corretamente.

Para as gravações controladas, como conhecemos o número de tramas transmitidas, podemos calcular a taxa de descodificação através de:

$$
PDR=\frac{N_{valid}}{N_{transmitted}}\times100
$$

Neste caso, o número de tramas transmitidas corresponde a 20.

Registámos também os valores estimados de SNR e CFO como parâmetros complementares à análise.

Durante os testes, verificámos que o equalizador COMB apresentava sistematicamente um valor de SNR de 42 dB. Por este motivo, não utilizámos este valor para realizar comparações diretas de SNR entre equalizadores.

Relativamente à gravação de referência da Week 5, não determinámos de forma independente o número total de tramas transmitidas.

Nos testes com o ADALM-Pluto, também não controlámos o tráfego Wi-Fi existente no canal.

Consequentemente, nestas duas situações, não foi possível calcular um PDR fiável para comparar o desempenho dos equalizadores.

## 5. Reprodução das experiências

Os circuitos GNU Radio, os respetivos códigos Python e os ficheiros CSV encontram-se organizados de acordo com as condições experimentais:

| Experiência | Ficheiros |
|---|---|
| Sinal de referência | [Baseline](https://github.com/Mariapeixoto12/SDR-project/tree/main/enhancements/equalizer_performance/baseline) |
| Ruído AWGN | [Noise](https://github.com/Mariapeixoto12/SDR-project/tree/main/enhancements/equalizer_performance/noise) |
| Multipath | [Multipath](https://github.com/Mariapeixoto12/SDR-project/tree/main/enhancements/equalizer_performance/multipath) |
| Fading | [Fading](https://github.com/Mariapeixoto12/SDR-project/tree/main/enhancements/equalizer_performance/fading) |
| Receção pelo ar | [ADALM-Pluto](https://github.com/Mariapeixoto12/SDR-project/tree/main/enhancements/equalizer_performance/pluto) |

Para reproduzir as experiências:

1. Abrir o respetivo ficheiro GRC no GNU Radio.
2. Confirmar o caminho da gravação no bloco File Source, quando aplicável.
3. Configurar os parâmetros do canal.
4. Selecionar o algoritmo de equalização no WiFi Frame Equalizer.
5. Gerar o código Python (F5) e executar o circuito (F6).

Os resultados são guardados automaticamente em ficheiros CSV nas respetivas pastas `results`.

## 6. Resultados experimentais

- [Consultar os resultados experimentais](https://github.com/Mariapeixoto12/SDR-project/wiki/Channel-Equalization-Experimental-Results)
- [Imagens dos ensaios realizados](https://github.com/Mariapeixoto12/SDR-project/tree/main/prints/equalizer_analysis)
