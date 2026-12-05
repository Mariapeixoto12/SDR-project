# Week 8 - Optimized Receiver

## Objetivo

Após a validação da receção de sinais Wi-Fi pelo ar,
procurámos melhorar o desempenho do recetor e reduzir
a carga computacional associada ao processamento
das amostras recebidas pelo ADALM-Pluto.

Pretendemos também facilitar a análise dos resultados
experimentais, automatizando a recolha de estatísticas
relativas às tramas descodificadas.

## Ficheiros associados

- [Circuito GNU Radio](week8_optimized.grc)
- [Código Python](WEEK8_OPTIMIZED.py)
- [MAC Frame Counter](WEEK8_OPTIMIZED_epy_block_0.py)
- [Análise dos resultados](analyze_results.py)
- [Resultados experimentais](results/)

## 1. Desativação dos blocos de visualização

Durante os primeiros testes com o Pluto, observámos
a ocorrência frequente de overflows e situações em
que a interface apresentava dificuldades em acompanhar
a receção de novas tramas.

Decidimos desativar os blocos de visualização e
diagnóstico que não eram necessários para o
funcionamento do recetor:

- Message Debug.
- Tag Debug.
- QT GUI Time Sink.
- QT GUI Vector Sink.

A desativação destes blocos pretende reduzir a carga
computacional e a quantidade de informação apresentada
no terminal.

Os blocos foram mantidos no circuito, permitindo
reativá-los quando necessário para fins de diagnóstico
e demonstração.

## 2. Substituição dos filtros FIR

Na implementação inicial, utilizávamos filtros FIR
com coeficientes unitários para calcular as somas
necessárias à autocorrelação e à estimação da potência.

Substituímos estes filtros por blocos Moving Average:

- Moving Average Complex para a autocorrelação.
- Moving Average Float para a potência do sinal.

Em ambos os blocos utilizámos:

| Parâmetro | Valor |
|---|---|
| Length | nwin |
| Scale | 1 |
| Max Iter | 4096 |
| NWin | 48 |

Como pretendemos calcular uma soma móvel e não
uma média aritmética, mantivemos o fator de escala
igual a 1.

Esta alteração permite implementar a operação
através de uma soma deslizante, evitando recalcular
integralmente a soma para cada nova amostra.

## 3. Normalização simétrica da autocorrelação

Na versão inicial, a autocorrelação era normalizada
utilizando uma única estimativa de potência.

Decidimos utilizar uma normalização simétrica,
considerando a energia das duas janelas de amostras
utilizadas no cálculo da autocorrelação.

A autocorrelação é dada por:

$$
P[n] = \sum_{k=0}^{N-1}
r[n-k]r^*[n-k-16]
$$

A energia do sinal é dada por:

$$
R[n] = \sum_{k=0}^{N-1}|r[n-k]|^2
$$

A nova métrica de deteção é dada por:

$$
M[n] =
\frac{|P[n]|}
{\sqrt{R[n]R[n-16]}+\epsilon}
$$

Utilizámos:

$$
\epsilon = 10^{-8}
$$

Este termo evita divisões por zero.

Para implementar esta alteração, acrescentámos:

- Delay de 16 amostras do tipo Float.
- Multiply do tipo Float.
- Transcendental configurado como sqrt.
- Add Const com o valor 1e-8.

A normalização simétrica permite obter uma métrica
limitada teoricamente entre 0 e 1, considerando
janelas corretamente alinhadas e energia não nula.

Durante os testes, observámos patamares próximos
de 1 associados à presença do Short Training Field.

Esta visualização permite analisar o funcionamento
da deteção de possíveis inícios de trama.

## 4. Remoção de operações redundantes

Identificámos um bloco Fast Multiply Const após
a FFT, configurado com um fator multiplicativo
unitário.

Como esta operação não alterava os valores
dos símbolos, desativámos o bloco e ligámos
diretamente a saída da FFT ao WiFi Frame Equalizer.

## 5. Dimensionamento do buffer

Durante os testes com o Pluto, avaliámos diferentes
tamanhos de buffer:

- 32768
- 65536
- 131072
- 262144
- 524288

Selecionámos provisoriamente um buffer de 262144
amostras para a versão otimizada.

Embora tenham sido observados resultados
promissores com esta configuração, o tráfego
Wi-Fi variou entre execuções.

Assim, não foi possível determinar rigorosamente
qual o tamanho de buffer que maximiza o desempenho.

## 6. Melhoramento do MAC Frame Counter

O MAC Frame Counter desenvolvido na Week 7
permitia inicialmente contabilizar as tramas
MAC válidas.

Na versão otimizada, acrescentámos:

- Medição do tempo de execução.
- Cálculo da taxa de receção.
- SNR médio.
- CFO médio.
- CFO absoluto médio.
- Identificação da modulação.
- Identificação da taxa de codificação.
- Identificação do débito binário nominal.
- Identificação do tipo e subtipo MAC.
- Comprimento das PDUs descodificadas.
- Exportação automática dos resultados para CSV.

As estatísticas são apresentadas com um intervalo
mínimo de cinco segundos, mediante a receção
de novas tramas.

A informação detalhada sobre a implementação
do contador encontra-se também documentada em:

[WEEK8_UPGRADED.md](WEEK8_UPGRADED.md)

## 7. Comparação dos equalizadores

Durante o desenvolvimento do recetor otimizado,
avaliámos os quatro algoritmos de equalização
disponíveis no módulo gr-ieee802-11:

- LS - Least Squares.
- LMS - Least Mean Squares.
- COMB - Comb Pilot Interpolation.
- STA - Spectral Temporal Averaging.

Inicialmente, selecionámos o LMS devido aos
resultados observados durante os primeiros
testes com o Pluto.

Posteriormente, realizámos 42 ensaios offline
em diferentes condições de canal, assim como
ensaios adicionais de receção pelo ar.

Os resultados encontram-se documentados na
pasta [melhoramentos](../melhoramentos/).

Não foi possível identificar um equalizador
consistentemente superior aos restantes.

Por esta razão, mantivemos provisoriamente
o LMS como algoritmo por defeito, sem concluir
que apresenta necessariamente melhor desempenho.

## 8. Configuração experimental

| Parâmetro | Valor |
|---|---|
| Fonte | ADALM-Pluto |
| Sample Rate | 20 MS/s |
| RF Bandwidth | 20 MHz |
| Buffer Size | 262144 |
| NWin | 48 |
| Threshold | 0.8 |
| Min Plateau | 16 |
| Sync Length | 320 |
| Delay | 320 |
| Equalizador | LMS |
| Report Interval | 5 s |

A frequência central e o URI do Pluto devem
ser atualizados de acordo com a rede Wi-Fi
e o dispositivo utilizado.

## 9. Validação experimental

Validámos o funcionamento da versão otimizada
utilizando uma rede Wi-Fi doméstica no canal 1,
correspondente a uma frequência de 2412 MHz.

Durante uma das execuções, obtivemos:

| Métrica | Resultado |
|---|---|
| Tramas válidas | 122 |
| Tempo decorrido | 6.05 s |
| Tramas/s | 20.18 |
| SNR médio | 30.53 dB |
| CFO médio | -3697.31 Hz |
| CFO absoluto médio | 7889.05 Hz |

### Modulações identificadas

| Modulação | Tramas |
|---|---:|
| BPSK | 6 |
| QPSK | 0 |
| 16-QAM | 116 |
| 64-QAM | 0 |

### Subtipos MAC identificados

| Subtipo | Tramas |
|---|---:|
| RTS | 42 |
| CTS | 33 |
| Block ACK | 30 |
| ACK | 14 |
| Null | 2 |
| QoS Null | 1 |

Estes resultados correspondem a uma atualização
intermédia das estatísticas e permitem validar
o funcionamento do recetor otimizado.

A receção de tramas RTS e CTS não demonstra,
por si só, a receção de pares consecutivos
sem perda de informação.

## 10. Limitações

Apesar das otimizações realizadas, continuámos
a observar overflows durante a receção pelo ar.

O desempenho permanece condicionado pelas
limitações de transferência USB, pela capacidade
de processamento do computador e pelas
características do tráfego Wi-Fi.

As melhorias introduzidas foram validadas
funcionalmente, mas o seu impacto individual
no desempenho ainda não foi quantificado
em condições completamente controladas.

## 11. Trabalho futuro

- Seleção manual do equalizador através de QT GUI Chooser.
- Visualização opcional da autocorrelação normalizada.
- Validação de tramas 64-QAM.
- Avaliação de tramas de diferentes comprimentos.
- Avaliação do PDR em função do SNR.
- Investigação do processamento dinâmico das tramas.
- Criação de uma versão final sem blocos desativados.
- Validação final utilizando diferentes redes Wi-Fi.

## Conclusão

Foi possível otimizar diferentes etapas da cadeia
de processamento OFDM e automatizar a recolha
de informação relativa às tramas recebidas.

A versão otimizada permite receber e descodificar
sinais Wi-Fi reais e facilita a análise experimental
do comportamento do recetor.

Apesar de não termos eliminado os overflows,
esta versão constitui a base para as experiências
adicionais e para o desenvolvimento do recetor final.