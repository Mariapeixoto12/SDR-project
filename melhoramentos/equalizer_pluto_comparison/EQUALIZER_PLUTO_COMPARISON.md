# Equalizer Pluto Comparison

## Objetivo

Após a comparação dos equalizadores LS, LMS, COMB
e STA utilizando sinais gravados e modelos de canal
controlados, decidimos avaliar o seu comportamento
durante a receção de sinais Wi-Fi reais através
do ADALM-Pluto.

Pretendemos perceber se a escolha do algoritmo de
equalização influencia significativamente o número
de tramas válidas recebidas pelo recetor otimizado.

## Configuração experimental

Partimos do circuito week8_optimized.grc, criando
uma versão independente destinada exclusivamente
à comparação dos equalizadores.

| Parâmetro | Valor |
|---|---|
| Fonte | ADALM-Pluto |
| Norma da rede Wi-Fi | IEEE 802.11n |
| Canal | 1 |
| Frequência central | 2412 MHz |
| Sample Rate | 20 MS/s |
| RF Bandwidth | 20 MHz |
| Buffer Size | 262144 |
| NWin | 48 |
| Threshold | 0.8 |
| Min Plateau | 16 |
| Sync Length | 320 |
| Gain Mode | Slow Attack |
| Report Interval | 5 s |

Mantivemos os restantes parâmetros do circuito
constantes, alterando apenas o algoritmo de
equalização e a sua identificação no MAC Frame
Counter.

Os resultados foram registados automaticamente
em ficheiros CSV.

## Primeira ronda de testes

Os equalizadores foram testados pela seguinte ordem:

LMS -> LS -> COMB -> STA

| Equalizador | Tramas válidas | Tempo (s) | Tramas/s | SNR médio (dB) | CFO absoluto médio (Hz) |
|---|---:|---:|---:|---:|---:|
| LMS | 13336 | 51.95 | 256.69 | 24.10 | 4678.34 |
| LS | 26326 | 55.20 | 476.89 | 24.22 | 4321.34 |
| COMB | 23418 | 55.49 | 422.06 | 42.00 | 4329.49 |
| STA | 22101 | 55.17 | 400.59 | 21.74 | 4632.91 |

Nesta primeira ronda, o LS apresentou a maior
taxa de receção, seguido pelo COMB e pelo STA.

Contrariamente aos primeiros ensaios realizados
durante a otimização da Week 8, o LMS apresentou
a menor taxa de receção.

## Segunda ronda de testes

De forma a avaliar a consistência dos resultados,
repetimos os testes pela ordem inversa.

| Equalizador | Tramas válidas | Tempo (s) | Tramas/s | SNR médio (dB) | CFO absoluto médio (Hz) |
|---|---:|---:|---:|---:|---:|
| STA | 3908 | 60.62 | 64.46 | 25.87 | 6540.65 |
| COMB | 870 | 62.80 | 13.85 | 42.00 | 7072.40 |
| LS | 2233 | 87.34 | 25.57 | 30.67 | 6741.41 |

Os valores apresentados correspondem às últimas
estatísticas disponíveis no terminal antes da
interrupção de cada execução.

## Comparação entre rondas

| Equalizador | Ronda 1 (tramas/s) | Ronda 2 (tramas/s) |
|---|---:|---:|
| LS | 476.89 | 25.57 |
| LMS | 256.69 | N/A |
| COMB | 422.06 | 13.85 |
| STA | 400.59 | 64.46 |

Observámos diferenças significativas entre
execuções realizadas com o mesmo equalizador.

O LS, por exemplo, passou de 476.89 tramas/s
na primeira ronda para 25.57 tramas/s na segunda.

Esta variabilidade demonstra que o número de
tramas válidas recebidas não depende apenas
do algoritmo de equalização.

## Modulações identificadas

### Primeira ronda

| Equalizador | BPSK | QPSK | 16-QAM | 64-QAM |
|---|---:|---:|---:|---:|
| LMS | 46 | 49 | 13241 | 0 |
| LS | 77 | 70 | 26179 | 0 |
| COMB | 77 | 66 | 23275 | 0 |
| STA | 57 | 242 | 21802 | 0 |

### Segunda ronda

| Equalizador | BPSK | QPSK | 16-QAM | 64-QAM |
|---|---:|---:|---:|---:|
| STA | 215 | 614 | 3079 | 0 |
| COMB | 54 | 23 | 793 | 0 |
| LS | 80 | 10 | 2143 | 0 |

Foi possível validar o funcionamento dos quatro
equalizadores com tramas BPSK, QPSK e 16-QAM.

A receção de tramas 64-QAM permanece por validar.

## Análise dos resultados

### Influência do tráfego Wi-Fi

Ao contrário dos ensaios realizados offline,
na receção pelo ar não conseguimos garantir
que os diferentes equalizadores recebem
exatamente o mesmo sinal.

A quantidade e o tipo de tramas transmitidas
pela rede variam ao longo do tempo.

Assim, uma maior quantidade de tramas válidas
não significa necessariamente que o algoritmo
de equalização apresenta melhor desempenho.

### Influência dos overflows

Durante as diferentes execuções continuámos
a observar overflows no terminal.

Estes podem provocar a perda de amostras e,
consequentemente, comprometer a deteção,
sincronização e descodificação das tramas.

Não conseguimos, por isso, isolar o efeito
do algoritmo de equalização dos restantes
fatores que influenciam o recetor.

### Estimação do SNR

Tal como nas experiências offline, o COMB
apresentou sistematicamente um SNR de 42 dB.

Este valor não foi utilizado para comparar
diretamente o desempenho dos equalizadores.

Os valores de SNR dos restantes algoritmos
correspondem às estimativas associadas às
tramas descodificadas com sucesso.

## Conclusão

Os ensaios realizados permitiram validar
o funcionamento dos quatro equalizadores
durante a receção de sinais Wi-Fi reais.

Nos ensaios offline, os algoritmos apresentaram
resultados semelhantes nas condições testadas.

Nos ensaios realizados com o Pluto, observámos
uma elevada variabilidade entre execuções,
incluindo execuções com o mesmo equalizador.

Assim, não foi possível identificar um algoritmo
universalmente superior aos restantes.

Podemos utilizar qualquer um dos quatro
equalizadores nas condições de funcionamento
já validadas.

Optámos por manter provisoriamente o LMS como
algoritmo por defeito, devido à sua capacidade
de adaptação às variações temporais do canal,
sem concluir que apresenta necessariamente
melhor desempenho.

## Melhoramento futuro

Pretendemos acrescentar um QT GUI Chooser
que permita selecionar manualmente o algoritmo
de equalização através da interface gráfica
do recetor.

Esta funcionalidade permitirá explorar
os quatro algoritmos sem alterar manualmente
as propriedades do WiFi Frame Equalizer
entre experiências.

A alteração do algoritmo durante a execução
e a atualização da identificação no MAC Frame
Counter deverão ser verificadas.