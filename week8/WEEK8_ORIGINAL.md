# Week 8 - Original Receiver

## Objetivo

Esta versão representa a configuração de referência
do recetor para a receção de sinais Wi-Fi pelo ar,
antes da introdução do MAC Frame Counter e das
otimizações realizadas posteriormente.

Pretendemos preservar as diferentes etapas de
desenvolvimento do recetor, permitindo comparar
as alterações introduzidas ao longo do projeto.

## Circuito

- [GNU Radio Flowgraph](week8_original.grc)
- [Código Python](week8_original.py)

Nesta versão utilizamos os blocos WiFi Parse MAC
e Message Debug para interpretar e visualizar
as informações relativas às tramas descodificadas.

Não utilizamos um Embedded Python Block para
contabilizar automaticamente as tramas.

## Configuração experimental

| Parâmetro | Valor |
|---|---|
| Fonte | ADALM-Pluto |
| Sample Rate | 20 MS/s |
| Frequência central | 2412 MHz |
| Canal Wi-Fi | 1 |
| Buffer Size | 32768 |
| Equalizador | LS |
| NWin | 48 |
| Threshold | 0.8 |
| Min Plateau | 16 |
| Sync Length | 320 |

## Validação experimental

Testámos esta versão utilizando a rede Wi-Fi
doméstica, configurada no canal 1 da banda
de 2.4 GHz.

Foi possível receber e descodificar tramas
MAC válidas, visualizando as informações
através do Message Debug.

Uma das tramas recebidas apresentou as
seguintes características:

| Parâmetro | Valor |
|---|---|
| Tipo | Data |
| Subtipo | QoS Null |
| Modulação | BPSK |
| SNR | 14.763 dB |
| CFO | -9915.24 Hz |
| Frame Length | 30 bytes |
| PDU Length | 26 bytes |

## Limitações

Durante a execução observámos overflows
e uma quantidade elevada de informação
apresentada no terminal.

A informação era apresentada individualmente
para cada trama, dificultando a análise
de um elevado número de tramas recebidas.

Não existia ainda um mecanismo automático
para contabilizar as tramas válidas,
calcular estatísticas ou exportar resultados.

## Evolução do recetor

Para facilitar a análise das tramas recebidas,
a versão Upgraded introduz um MAC Frame Counter.

Posteriormente, a versão Optimized acrescenta
otimizações ao processamento do sinal e
melhora a recolha de estatísticas.

- [Week 8 Upgraded](week8_upgrated.grc)
- [Week 8 Optimized](week8_optimized.grc)

Esta versão Original foi reconstruída a partir
do circuito Upgraded, retirando o MAC Frame
Counter, de forma a preservar uma configuração
de referência sem este bloco.