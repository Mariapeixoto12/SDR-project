# Week 8 - Optimized Receiver

## Objetivo

Após a validação da versão Upgraded, desenvolvemos uma versão otimizada do recetor com o objetivo de reduzir a carga computacional e melhorar a análise automática das tramas recebidas.

Nesta versão, para além da receção e descodificação das tramas, passámos também a recolher estatísticas automaticamente e a exportar os resultados para ficheiros CSV, permitindo gerar gráficos a partir dos dados obtidos.

## Circuito

![Circuito da versão Optimized](https://raw.githubusercontent.com/Mariapeixoto12/SDR-project/main/prints/week8/optimized/flowgraph_op.png)

*Figura 1 - Circuito da versão Optimized.*

- [GNU Radio Flowgraph](https://github.com/Mariapeixoto12/SDR-project/blob/main/week8/optimized/week8_optimized.grc)
- [Código Python](https://github.com/Mariapeixoto12/SDR-project/blob/main/week8/optimized/WEEK8_OPTIMIZED.py)
- [MAC Frame Counter](https://github.com/Mariapeixoto12/SDR-project/blob/main/week8/optimized/WEEK8_OPTIMIZED_epy_block_0.py)
- [Programa de análise](https://github.com/Mariapeixoto12/SDR-project/blob/main/week8/optimized/analyze_results.py)

## Alterações introduzidas

Nesta versão, desativámos blocos de visualização e reduzimos a quantidade de informação impressa no terminal, de forma a tornar a execução mais leve.

Melhorámos também o bloco `MAC Frame Counter`, que passou a apresentar:

- número de tramas válidas;
- tempo de execução;
- taxa de receção;
- SNR médio;
- CFO médio;
- CFO absoluto médio;
- distribuição das modulações;
- tipos e subtipos MAC.

Além disso, os resultados passaram a ser guardados automaticamente em ficheiros CSV para posterior análise.

## Configuração experimental

Tal como na versão anterior, utilizámos uma rede Wi-Fi no canal 6 da banda de 2.4 GHz.

```powershell
netsh wlan show interfaces
```

![Configuração da rede Wi-Fi](https://raw.githubusercontent.com/Mariapeixoto12/SDR-project/main/prints/week8/optimized/hotspot_configuration_optimized.png)

*Figura 2 - Configuração da rede Wi-Fi utilizada na validação da versão Optimized.*

Os principais parâmetros utilizados foram:

| Parâmetro | Valor |
|---|---|
| Fonte | ADALM-Pluto |
| Frequência central | 2437 MHz |
| Canal Wi-Fi | 6 |
| Sample Rate | 20 MS/s |
| RF Bandwidth | 20 MHz |
| Buffer Size | 262144 |
| NWin | 48 |
| Threshold | 0.8 |
| Min Plateau | 16 |
| Sync Length | 320 |
| Delay | 320 |
| Equalizador | LMS |

## Validação experimental

Durante a execução, o recetor apresentou automaticamente estatísticas acumuladas relativas às tramas descodificadas.

![Estatísticas durante a execução](https://raw.githubusercontent.com/Mariapeixoto12/SDR-project/main/prints/week8/optimized/receiver_statistics.png)

*Figura 3 - Estatísticas apresentadas durante a execução.*

No ensaio considerado, conseguimos receber e descodificar **65 tramas MAC válidas**.

Após terminar a execução, foi apresentado um resumo final com os principais resultados:

![Estatísticas finais](https://raw.githubusercontent.com/Mariapeixoto12/SDR-project/main/prints/week8/optimized/final_statistics.png)

*Figura 4 - Estatísticas finais da execução.*

Os resultados principais foram os seguintes:

| Parâmetro | Resultado |
|---|---|
| Equalizador | LMS |
| Tramas válidas | 65 |
| Tempo de execução | 31.94 s |
| Taxa de receção | 2.04 tramas/s |
| SNR médio | 22.37 dB |
| CFO médio | 2017.66 Hz |
| CFO absoluto médio | 8776.59 Hz |

Os resultados desta execução foram guardados no seguinte ficheiro CSV:

[receiver_LMS_20261206_124922_036310.csv](https://github.com/Mariapeixoto12/SDR-project/blob/main/week8/optimized/results/receiver_LMS_20261206_124922_036310.csv)

## Análise dos resultados

Para analisar os resultados guardados nos ficheiros CSV, desenvolvemos o programa `analyze_results.py`, que permite gerar automaticamente os gráficos.

```powershell
python week8/optimized/analyze_results.py
```

Por defeito, o programa analisa o ficheiro CSV mais recente. Também é possível indicar diretamente o ficheiro pretendido.

```powershell
python week8/optimized/analyze_results.py week8/optimized/results/receiver_LMS_20261206_124922_036310.csv
```

### Evolução do SNR

![SNR](https://raw.githubusercontent.com/Mariapeixoto12/SDR-project/main/week8/optimized/results/plots/receiver_LMS_20261206_124922_036310/snr_evolution.png)

*Figura 5 - Evolução temporal do SNR.*

Observámos variações do SNR entre aproximadamente 9 e 33 dB, tendo sido obtido um valor médio de 22.37 dB.

### Evolução do CFO

![CFO](https://raw.githubusercontent.com/Mariapeixoto12/SDR-project/main/week8/optimized/results/plots/receiver_LMS_20261206_124922_036310/cfo_evolution.png)

*Figura 6 - Evolução temporal do CFO.*

![CFO absoluto](https://raw.githubusercontent.com/Mariapeixoto12/SDR-project/main/week8/optimized/results/plots/receiver_LMS_20261206_124922_036310/absolute_cfo_evolution.png)

*Figura 7 - Evolução temporal do CFO absoluto.*

Verificámos desvios positivos e negativos do CFO. O valor do CFO absoluto médio foi superior ao CFO médio, o que mostra que os desvios positivos e negativos se compensam parcialmente quando se calcula a média simples.

### Número acumulado de tramas

![Tramas acumuladas](https://raw.githubusercontent.com/Mariapeixoto12/SDR-project/main/week8/optimized/results/plots/receiver_LMS_20261206_124922_036310/cumulative_frames.png)

*Figura 8 - Número acumulado de tramas válidas.*

Foram descodificadas 65 tramas válidas e observou-se uma receção não uniforme ao longo do tempo, com maior concentração entre os 15 e os 18 segundos.

### Distribuição das modulações

![Modulações](https://raw.githubusercontent.com/Mariapeixoto12/SDR-project/main/week8/optimized/results/plots/receiver_LMS_20261206_124922_036310/modulation_distribution.png)

*Figura 9 - Distribuição das modulações.*

A modulação predominante foi **16-QAM**, seguida de **BPSK** e **QPSK**. Não foram identificadas tramas 64-QAM neste ensaio.

### Distribuição dos tipos e subtipos MAC

![Tipos MAC](https://raw.githubusercontent.com/Mariapeixoto12/SDR-project/main/week8/optimized/results/plots/receiver_LMS_20261206_124922_036310/frame_type_distribution.png)

*Figura 10 - Distribuição dos tipos MAC.*

![Subtipos MAC](https://raw.githubusercontent.com/Mariapeixoto12/SDR-project/main/week8/optimized/results/plots/receiver_LMS_20261206_124922_036310/frame_subtype_distribution.png)

*Figura 11 - Distribuição dos subtipos MAC.*

Foram identificadas **54 tramas Control** e **11 tramas Data**, sendo os subtipos **ACK** e **RTS** os mais frequentes.

### SNR por modulação

![SNR por modulação](https://raw.githubusercontent.com/Mariapeixoto12/SDR-project/main/week8/optimized/results/plots/receiver_LMS_20261206_124922_036310/snr_by_modulation.png)

*Figura 12 - Distribuição do SNR por modulação.*

Observámos que as tramas BPSK apresentaram, em geral, valores de SNR inferiores, enquanto as tramas QPSK apresentaram os valores mais elevados neste ensaio.

Como o tráfego Wi-Fi não foi controlado, estes resultados não permitem comparar diretamente o desempenho das diferentes modulações.

## Conclusão

Conseguimos validar o funcionamento da versão Optimized do recetor e confirmar a exportação automática dos resultados para CSV, bem como a geração automática de gráficos.

Esta versão permitiu obter uma análise mais completa das tramas recebidas e facilitou significativamente a interpretação dos resultados experimentais.

## Referências

- [An IEEE 802.11a/g/p OFDM Receiver for GNU Radio - Bloessl et al.](https://doi.org/10.1145/2491246.2491248)
- [gr-ieee802-11](https://github.com/bastibl/gr-ieee802-11)

## Utilização de IA

O ChatGPT foi utilizado como apoio na organização da documentação e na resolução de problemas durante o desenvolvimento.