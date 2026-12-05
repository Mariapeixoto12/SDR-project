# Equalizer Comparison

## Objetivo

Comparar o funcionamento dos equalizadores LS, LMS,
COMB e STA utilizando o mesmo sinal de referência,
sem introduzir perturbações adicionais no canal.

## Configuração experimental

Partimos do recetor otimizado desenvolvido na Week 8,
substituindo o PlutoSDR Source pelo File Source e
acrescentando novamente o Throttle.

| Parâmetro | Valor |
|---|---|
| Sinal | week5_referencia.bin |
| Sample Rate | 20 MS/s |
| Playback Rate | 10000 |
| NWin | 48 |
| Threshold | 0.8 |
| Min Plateau | 16 |
| Sync Length | 320 |
| Delay | 320 |
| Repeat | No |
| Modulação | BPSK |
| Ruído adicional | Nenhum |

## Experiência 1 - Sinal sem ruído adicional

Nesta primeira experiência, utilizámos o sinal
week5_referencia.bin, mantendo os parâmetros do
recetor constantes e alterando apenas o algoritmo
de equalização.

| Equalizador | Tramas válidas | SNR médio (dB) | CFO absoluto médio (Hz) | Tempo (s) | Tramas/s |
|---|---:|---:|---:|---:|---:|
| LS | 16 | 154.83 | 0.00 | 4.84 | 3.30 |
| LMS | 15 | 155.94 | 0.00 | 4.84 | 3.10 |
| COMB | 16 | 42.00 | 0.00 | 4.83 | 3.31 |
| STA | 16 | 153.41 | 0.00 | 4.83 | 3.31 |

## Análise dos resultados

Os quatro equalizadores conseguiram descodificar
tramas BPSK válidas, apresentando resultados
semelhantes em termos do número de tramas recebidas.

Como utilizámos um sinal de referência praticamente
ideal, estes resultados permitem validar o funcionamento
dos algoritmos, mas não determinar qual apresenta
melhor desempenho em condições de canal adversas.

Os valores elevados de SNR apresentados pelo LS,
LMS e STA estão associados à ausência de ruído
adicional no sinal de referência, não representando
condições realistas de receção pelo ar.

Observámos também uma diferença significativa no SNR
apresentado pelo COMB, cuja origem deverá ser
investigada na implementação do algoritmo.

A diferença de uma trama entre o LMS e os restantes
equalizadores não é suficiente para concluir que
existe uma diferença de desempenho.

## Conclusão

Foi possível validar o funcionamento dos quatro
equalizadores com o sinal de referência.

Na próxima experiência, pretendemos introduzir
ruído controlado para avaliar o comportamento dos
equalizadores em diferentes condições.