# Week 8 - Upgraded Receiver

## Objetivo

Nesta fase, adaptámos o recetor desenvolvido nas semanas anteriores para receber sinais Wi-Fi reais através do ADALM-Pluto.

O principal objetivo foi validar a interoperabilidade do recetor com sinais Wi-Fi pelo ar e facilitar a monitorização das tramas descodificadas através de um contador automático de tramas MAC válidas.

## Circuito

![Circuito da versão Upgraded](https://raw.githubusercontent.com/Mariapeixoto12/SDR-project/main/prints/week8/upgraded/pluto_flowgraph_.png)

*Figura 1 - Circuito da versão Upgraded para receção de sinais Wi-Fi pelo ar.*

- [GNU Radio Flowgraph](https://github.com/Mariapeixoto12/SDR-project/blob/main/week8/upgraded/week8_upgrated.grc)
- [Código Python](https://github.com/Mariapeixoto12/SDR-project/blob/main/week8/upgraded/WEEK8_UPGRADED.py)
- [MAC Frame Counter](https://github.com/Mariapeixoto12/SDR-project/blob/main/week8/upgraded/WEEK8_UPGRADED_epy_block_0.py)

## Alterações introduzidas

Nesta versão, substituímos o `File Source` pelo `PlutoSDR Source`, removemos o `Throttle` e ajustámos a frequência central para o canal Wi-Fi utilizado.

Mantivemos a cadeia principal de sincronização e descodificação, acrescentando um bloco programável `MAC Frame Counter`, que permite contabilizar automaticamente as tramas MAC válidas recebidas.

## Configuração experimental

Para os ensaios, ligámos o computador a uma rede Wi-Fi e identificámos os seus parâmetros através do comando:

```powershell
netsh wlan show interfaces
```

![Configuração da rede Wi-Fi](https://raw.githubusercontent.com/Mariapeixoto12/SDR-project/main/prints/week8/upgraded/hotspot_configuration.png)

*Figura 2 - Identificação dos parâmetros da rede Wi-Fi utilizada nos ensaios.*

A rede utilizada operava no canal 6 da banda de 2.4 GHz, correspondente a uma frequência central de 2437 MHz.

Os principais parâmetros utilizados foram:

| Parâmetro | Valor |
|---|---|
| Fonte | ADALM-Pluto |
| Frequência central | 2437 MHz |
| Canal Wi-Fi | 6 |
| Sample Rate | 20 MS/s |
| RF Bandwidth | 20 MHz |
| Buffer Size | 32768 |
| NWin | 48 |
| Threshold | 0.8 |
| Min Plateau | 16 |
| Sync Length | 320 |
| Delay | 320 |
| Equalizador | LS |

## Validação experimental

Durante os testes, verificámos que o recetor conseguia receber e descodificar tramas Wi-Fi reais.

Para facilitar a monitorização da receção, utilizámos o bloco `MAC Frame Counter`, que apresenta no terminal o número acumulado de tramas válidas.

![MAC Frame Counter](https://raw.githubusercontent.com/Mariapeixoto12/SDR-project/main/prints/week8/upgraded/mac_counter.png)

*Figura 3 - Contagem automática de tramas MAC válidas durante a execução.*

Esta funcionalidade tornou a análise mais simples, uma vez que deixou de ser necessário acompanhar manualmente toda a informação apresentada pelo `Message Debug`.

## Exemplo de trama descodificada

Através do `Message Debug`, conseguimos identificar uma trama do tipo **Control** e subtipo **Block ACK**.

![Block ACK](https://raw.githubusercontent.com/Mariapeixoto12/SDR-project/main/prints/week8/upgraded/block_ack.png)

*Figura 4 - Exemplo de trama Block ACK descodificada.*

Esta observação confirmou que o recetor estava a funcionar corretamente e a descodificar tramas MAC válidas a partir de sinais recebidos pelo ar.

## Observações

Apesar do funcionamento correto do recetor, verificámos que a utilização simultânea do `Message Debug` e dos blocos de visualização tornava a execução mais pesada.

Além disso, o `MAC Frame Counter` nesta versão apenas contabilizava tramas válidas, não apresentando ainda estatísticas detalhadas como SNR, CFO ou distribuição das modulações.

## Conclusão

Conseguimos validar a receção de sinais Wi-Fi reais com o ADALM-Pluto e confirmar o funcionamento do recetor em ambiente real.

Esta versão serviu de base para a versão seguinte, **Optimized**, onde melhorámos a eficiência do recetor e automatizámos a análise dos resultados.

[Week 8 - Optimized Receiver](https://github.com/Mariapeixoto12/SDR-project/wiki/Week-8-Optimized-Receiver)

## Referências

- [An IEEE 802.11a/g/p OFDM Receiver for GNU Radio - Bloessl et al.](https://doi.org/10.1145/2491246.2491248)
- [gr-ieee802-11](https://github.com/bastibl/gr-ieee802-11)

## Utilização de IA

O ChatGPT foi utilizado como apoio na organização da documentação e na resolução de problemas durante o desenvolvimento.