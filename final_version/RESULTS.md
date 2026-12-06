
# Recetor final - Resultados experimentais

## 1. Receção de sinais Wi-Fi reais

Para validar a versão final do recetor, realizámos testes de receção de sinais Wi-Fi reais através do ADALM-Pluto.

Inicialmente, utilizámos o equalizador STA, com uma frequência central de 2.412 GHz, correspondente ao canal 1.

Durante a execução, obtivemos os seguintes resultados:

| Parâmetro | Primeiro registo | Segundo registo |
|---|---:|---:|
| Tempo decorrido (s) | 5.27 | 10.39 |
| Tramas MAC válidas | 183 | 295 |
| Tramas/s | 34.75 | 28.39 |
| SNR médio (dB) | 24.37 | 24.27 |
| CFO médio (Hz) | -3958.96 | -3779.82 |
| CFO absoluto médio (Hz) | 3958.96 | 3779.82 |

Estes valores correspondem a dois registos acumulados da mesma execução e não a dois testes independentes.

![Estatísticas do recetor com STA](https://raw.githubusercontent.com/Mariapeixoto12/SDR-project/main/prints/final_version/pluto_receiver_statistics.png)

*Figura 1 - Estatísticas do recetor durante a receção de sinais Wi-Fi reais com o equalizador STA.*

No segundo registo, obtivemos a seguinte distribuição das tramas descodificadas:

| Modulação | Tramas válidas |
|---|---:|
| BPSK | 171 |
| QPSK | 42 |
| 16-QAM | 82 |
| 64-QAM | 0 |
| Total | 295 |

| Tipo de trama MAC | Tramas válidas |
|---|---:|
| Control | 293 |
| Data | 2 |
| Management | 0 |
| Outros | 0 |

Conseguimos descodificar tramas com diferentes modulações, verificando-se uma predominância de tramas de controlo.

A ausência de tramas 64-QAM neste teste não significa que o recetor não seja capaz de descodificar esta modulação, uma vez que não controlámos as características das tramas transmitidas.

## 2. Validação da versão final

Após a reorganização do projeto, voltámos a testar o recetor, desta vez com uma frequência central de 2.437 GHz, correspondente ao canal 6.

Confirmámos também o funcionamento da seleção dinâmica do equalizador, alterando de STA para LMS durante a execução.

A alteração permitiu iniciar um novo segmento de receção, reiniciar as estatísticas e criar um novo ficheiro CSV, sem interromper a execução do circuito.

Para a análise dos gráficos, utilizámos o seguinte ficheiro:

[receiver_LMS_20261206_155547_120018.csv](https://github.com/Mariapeixoto12/SDR-project/blob/main/final_version/results/receiver_LMS_20261206_155547_120018.csv)

### Estatísticas obtidas

| Parâmetro | Valor |
|---|---:|
| Equalizador | LMS |
| Frequência central | 2.437 GHz |
| Tramas MAC válidas | 8 |
| Tempo até à última trama (s) | 7.234 |
| SNR médio (dB) | 23.61 |
| SNR mínimo (dB) | 15.66 |
| SNR máximo (dB) | 30.46 |
| Desvio-padrão do SNR (dB) | 4.96 |
| CFO médio (kHz) | 6.01 |
| CFO absoluto médio (kHz) | 8.15 |
| Desvio-padrão do CFO (kHz) | 5.98 |

## 3. Análise dos resultados

### Evolução do SNR

![Evolução do SNR](https://raw.githubusercontent.com/Mariapeixoto12/SDR-project/main/final_version/results/plots/receiver_LMS_20261206_155547_120018/snr_evolution.png)

*Figura 2 - Evolução do SNR estimado nas tramas descodificadas.*

O SNR apresentou valores entre 15.66 e 30.46 dB, com uma média de 23.61 dB.

Esta variação é expectável na receção de tráfego Wi-Fi real, onde as condições de receção podem variar entre tramas.

### Evolução do CFO

![Evolução do CFO](https://raw.githubusercontent.com/Mariapeixoto12/SDR-project/main/final_version/results/plots/receiver_LMS_20261206_155547_120018/cfo_evolution.png)

*Figura 3 - Evolução do desvio de frequência estimado.*

Durante a receção, obtivemos valores positivos e negativos de CFO, com um valor absoluto médio de aproximadamente 8.15 kHz.

Estes valores correspondem às estimativas do desvio de frequência associadas às tramas descodificadas e não ao erro residual após a correção.

Os gráficos de SNR e CFO representam estimativas individuais para cada trama válida, não correspondendo a medições contínuas do canal.

### Número de tramas válidas

![Número acumulado de tramas válidas](https://raw.githubusercontent.com/Mariapeixoto12/SDR-project/main/final_version/results/plots/receiver_LMS_20261206_155547_120018/cumulative_frames.png)

*Figura 4 - Evolução do número acumulado de tramas MAC válidas.*

Durante este teste, foram descodificadas oito tramas.

Observámos que a receção não ocorreu de forma uniforme ao longo do tempo, o que pode estar associado à variação do tráfego Wi-Fi e às limitações na aquisição das amostras.

### Distribuição das modulações

![Distribuição das modulações](https://raw.githubusercontent.com/Mariapeixoto12/SDR-project/main/final_version/results/plots/receiver_LMS_20261206_155547_120018/modulation_distribution.png)

*Figura 5 - Distribuição das modulações das tramas descodificadas.*

| Modulação | Tramas válidas |
|---|---:|
| BPSK | 2 |
| QPSK | 0 |
| 16-QAM | 6 |
| 64-QAM | 0 |

Neste teste, a maioria das tramas descodificadas utilizava modulação 16-QAM.

### Distribuição das tramas MAC

![Distribuição dos subtipos MAC](https://raw.githubusercontent.com/Mariapeixoto12/SDR-project/main/final_version/results/plots/receiver_LMS_20261206_155547_120018/frame_subtype_distribution.png)

*Figura 6 - Distribuição dos subtipos das tramas MAC descodificadas.*

| Tipo MAC | Subtipo | Tramas válidas |
|---|---|---:|
| Control | RTS | 4 |
| Control | ACK | 3 |
| Data | QoS Null | 1 |

A identificação destes diferentes subtipos permitiu validar não só a descodificação das tramas, mas também a interpretação da informação presente no cabeçalho MAC.

## 4. Dados experimentais

Os ficheiros CSV e os gráficos gerados durante os testes encontram-se disponíveis em:

- [Resultados experimentais](https://github.com/Mariapeixoto12/SDR-project/tree/main/final_version/results)
- [Gráficos do teste com LMS](https://github.com/Mariapeixoto12/SDR-project/tree/main/final_version/results/plots/receiver_LMS_20261206_155547_120018)
- [Resumo estatístico](https://github.com/Mariapeixoto12/SDR-project/blob/main/final_version/results/plots/receiver_LMS_20261206_155547_120018/summary.csv)

## 5. Limitações

Apesar de termos conseguido receber e descodificar tramas Wi-Fi reais, continuámos a observar overflows durante a aquisição das amostras, não sendo possível garantir uma receção contínua sem perdas.

Como não controlámos o tráfego Wi-Fi presente no canal, não foi possível determinar o número total de tramas transmitidas e, consequentemente, calcular o PDR.

Também não podemos comparar diretamente os resultados obtidos com STA e LMS, uma vez que os testes foram realizados em condições diferentes.

Os valores de SNR e CFO apresentados dizem respeito apenas às tramas descodificadas com sucesso. Para além disso, o número reduzido de tramas no último teste limita a representatividade estatística dos resultados.

## 6. Conclusão

Com a versão final do recetor, conseguimos receber e descodificar sinais IEEE 802.11 OFDM reais através do ADALM-Pluto, identificar diferentes modulações e interpretar os tipos e subtipos das tramas MAC.

Conseguimos também alterar o algoritmo de equalização durante a execução, guardar separadamente os resultados de cada segmento de receção e automatizar a sua análise através da geração de gráficos e resumos estatísticos.

Apesar das limitações associadas à aquisição das amostras, consideramos que os resultados obtidos permitiram validar o funcionamento da cadeia de receção desenvolvida ao longo do projeto.

---

[Consultar a implementação do recetor final](https://github.com/Mariapeixoto12/SDR-project/wiki/Final-Receiver-Implementation)
