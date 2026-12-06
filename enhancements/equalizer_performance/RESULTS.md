
# Avaliação do desempenho dos equalizadores - Resultados experimentais

## 1. Testes preliminares com BPSK

Inicialmente, utilizámos a gravação de referência da Week 5 para comparar o comportamento dos quatro equalizadores em diferentes condições de canal.

| Condição | LS | LMS | COMB | STA |
|---|---:|---:|---:|---:|
| Referência, sem perturbações adicionais | 16 | 15 | 16 | 16 |
| Multipath, taps [1, 0, 0.5], Noise Voltage = 0.1 | 23 | 23 | 23 | 23 |
| Fading Rayleigh, 1000 Hz, Noise Voltage = 0.1 | 22 | 22 | 22 | 22 |

Nos testes com ruído AWGN, também obtivemos números semelhantes de tramas descodificadas entre os diferentes equalizadores, para os mesmos valores de Noise Voltage.

Estes testes preliminares não permitiram identificar uma vantagem significativa de um equalizador relativamente aos restantes.

Como não determinámos de forma independente o número de tramas transmitidas na gravação de referência, os valores apresentados correspondem apenas ao número de tramas válidas e não ao PDR.

## 2. Testes controlados com 64-QAM - Multipath

Para avaliar o comportamento dos equalizadores em condições mais exigentes, utilizámos a gravação controlada desenvolvida no melhoramento anterior.

Esta gravação contém 20 tramas, com um payload de 1500 bytes e modulação 64-QAM 3/4.

### 2.1 Reflexão sem ruído adicional

Configurámos os coeficientes do canal como `[1, 0, 0.5]`, sem introduzir ruído adicional.

| Equalizador | Tramas válidas | Taxa de descodificação |
|---|---:|---:|
| LS | 20 | 100% |
| LMS | 20 | 100% |
| COMB | 0 | 0% |
| STA | 20 | 100% |

Verificámos que os equalizadores LS, LMS e STA conseguiram descodificar todas as tramas.

No caso do COMB, apesar de serem detetados preâmbulos, não conseguimos descodificar nenhuma trama válida. Esta observação indica um problema numa etapa posterior à deteção, não permitindo atribuir a falha exclusivamente à sincronização.

### 2.2 Variação da amplitude da reflexão - COMB

Tendo em conta os resultados anteriores, decidimos variar a amplitude da reflexão para avaliar o comportamento do equalizador COMB.

| Amplitude da reflexão | Tramas válidas | Taxa de descodificação |
|---:|---:|---:|
| 0.10 | 20 | 100% |
| 0.15 | 20 | 100% |
| 0.175 | 19 | 95% |
| 0.19 | 0 | 0% |
| 0.50 | 0 | 0% |

![COMB com amplitude de reflexão reduzida](https://raw.githubusercontent.com/Mariapeixoto12/SDR-project/main/prints/equalizer_analysis/multipath_64qam/190845.png)

*Figura 1 - Descodificação bem-sucedida utilizando o equalizador COMB com uma amplitude de reflexão reduzida.*

![COMB sem tramas válidas](https://raw.githubusercontent.com/Mariapeixoto12/SDR-project/main/prints/equalizer_analysis/multipath_64qam/191053.webp)

*Figura 2 - Ausência de tramas válidas durante um dos testes com o equalizador COMB.*

Observámos uma redução acentuada do número de tramas descodificadas quando aumentámos a amplitude da reflexão de 0.175 para 0.19.

Estes resultados demonstram a sensibilidade do COMB à amplitude da reflexão nas condições testadas. No entanto, não permitem estabelecer um limite de funcionamento universal para este equalizador.

### 2.3 Multipath com ruído adicional

Posteriormente, introduzimos ruído adicional no canal, utilizando a seguinte configuração:

| Parâmetro | Valor |
|---|---|
| Channel Taps | [1, 0, 0.5] |
| Noise Voltage | 0.035 |
| Modulação | 64-QAM 3/4 |
| Tramas transmitidas | 20 |

Obtivemos os seguintes resultados:

| Equalizador | Tramas válidas | Taxa de descodificação | SNR médio (dB) |
|---|---:|---:|---:|
| LS | 20 | 100% | 29.92 |
| LMS | 13 | 65% | 29.99 |
| STA | 20 | 100% | 29.92 |
| COMB | Não testado | — | — |

Verificámos que os equalizadores LS e STA mantiveram a capacidade de descodificar todas as tramas, enquanto o LMS descodificou apenas 13.

Apesar de o LMS apresentar um SNR médio ligeiramente superior, o número de tramas descodificadas foi inferior. Isto mostra que o SNR médio das tramas válidas, isoladamente, não é suficiente para avaliar o desempenho global do recetor.

O parâmetro Noise Voltage corresponde à configuração do modelo de canal e não a um valor de SNR calibrado.

Os resultados obtidos são específicos da gravação e da seed utilizadas.

## 3. Testes controlados com 64-QAM - Fading

Para avaliar o comportamento dos equalizadores num canal variável no tempo, utilizámos o modelo de fading Rayleigh com diferentes frequências de Doppler.

| Equalizador | 500 Hz | 1000 Hz | 2000 Hz |
|---|---:|---:|---:|
| LS | 7/20 | 1/20 | 1/20 |
| LMS | 18/20 | 18/20 | 10/20 |
| COMB | 18/20 | 16/20 | 5/20 |
| STA | 18/20 | 18/20 | 11/20 |

![Resultados STA a 1000 Hz](https://raw.githubusercontent.com/Mariapeixoto12/SDR-project/main/prints/equalizer_analysis/fading_64qam/193444.png)

*Figura 3 - Descodificação de 18 tramas válidas utilizando o equalizador STA, com uma frequência de Doppler de 1000 Hz.*

Observámos que o LS apresentou o menor número de tramas descodificadas nas três frequências de Doppler testadas.

Os equalizadores STA e LMS apresentaram os resultados mais consistentes, conseguindo descodificar 18 das 20 tramas para frequências de Doppler de 500 e 1000 Hz.

Com o aumento da frequência de Doppler para 2000 Hz, verificámos uma redução do número de tramas descodificadas pelo LMS, COMB e STA.

O STA apresentou o melhor resultado nesta condição, com 11 tramas válidas, seguido do LMS, com 10.

No entanto, a diferença de apenas uma trama entre estes dois equalizadores não é suficiente para concluir que o STA apresenta um desempenho superior em todas as condições de fading.

## 4. Receção de sinais Wi-Fi reais - ADALM-Pluto

Testámos também os quatro equalizadores utilizando o ADALM-Pluto para receber sinais Wi-Fi reais.

Durante estas experiências, observámos diferenças significativas no número de tramas válidas entre execuções.

Como não controlámos a quantidade de tráfego Wi-Fi presente no canal nem a ocorrência de overflows durante a aquisição das amostras, não foi possível estabelecer uma comparação direta e fiável entre os equalizadores.

Estes testes permitiram, contudo, validar o funcionamento dos quatro algoritmos na receção de sinais Wi-Fi pelo ar.

## 5. Conclusão

Os testes preliminares com BPSK não evidenciaram diferenças significativas entre os quatro equalizadores.

A utilização de gravações controladas com 64-QAM permitiu identificar diferenças mais relevantes:

- LS e STA descodificaram todas as tramas no teste combinado de multipath e ruído.
- LMS e STA apresentaram os resultados mais consistentes nas condições de fading testadas.
- COMB apresentou uma elevada sensibilidade ao aumento da amplitude da reflexão.
- LS apresentou dificuldades na descodificação de tramas em canais variáveis no tempo.

Estes resultados permitiram compreender melhor o comportamento dos diferentes equalizadores em função das condições do canal.

Contudo, o número limitado de tramas, as seeds utilizadas e a utilização de uma configuração fixa de modulação e payload não permitem generalizar os resultados para todas as condições de comunicação.

O SNR apresentado pelo recetor é calculado a partir das tramas descodificadas com sucesso, não correspondendo a uma medição independente do SNR do canal.

## 6. Dados experimentais

Os ficheiros CSV obtidos durante as experiências encontram-se disponíveis nas seguintes pastas:

- [Baseline - Sinal de referência](https://github.com/Mariapeixoto12/SDR-project/tree/main/enhancements/equalizer_performance/baseline/results)
- [Noise - Ruído AWGN](https://github.com/Mariapeixoto12/SDR-project/tree/main/enhancements/equalizer_performance/noise/results)
- [Multipath](https://github.com/Mariapeixoto12/SDR-project/tree/main/enhancements/equalizer_performance/multipath/results)
- [Fading](https://github.com/Mariapeixoto12/SDR-project/tree/main/enhancements/equalizer_performance/fading/results)
- [ADALM-Pluto](https://github.com/Mariapeixoto12/SDR-project/tree/main/enhancements/equalizer_performance/pluto/results)

As imagens dos ensaios encontram-se disponíveis em:

- [Prints dos resultados experimentais](https://github.com/Mariapeixoto12/SDR-project/tree/main/prints/equalizer_analysis)

---

[Consultar a implementação e fundamentação teórica](https://github.com/Mariapeixoto12/SDR-project/wiki/Channel-Equalization-Implementation)
