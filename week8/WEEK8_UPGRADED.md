# Week 8 - Interoperability

## Objetivo

Nesta semana, partimos do circuito desenvolvido na Week 7 Upgraded e adaptámos o recetor para receber sinais Wi-Fi pelo ar, utilizando o ADALM-Pluto.

Esta experiência teve como base a secção 3 (Interoperability) do artigo de Bloessl et al.

## Alterações ao circuito

Para realizar a receção pelo ar, efetuámos as seguintes alterações:

- Substituição do File Source pelo PlutoSDR Source.
- Desativação do Throttle, uma vez que a aquisição passa a ser controlada pelo hardware.
- Configuração da frequência de amostragem para 20 MS/s.
- Atualização da frequência central e da largura de banda utilizadas pelo recetor.
- Desativação dos ramos de visualização utilizados nas experiências anteriores com amostras gravadas.
- Manutenção do MAC Frame Counter desenvolvido na Week 7.

A restante cadeia de processamento OFDM foi mantida.

![Circuito da Week 8](../prints/week8/pluto_flowgraph.png)

*Figura 1 - Circuito adaptado para a receção pelo ar.*

## Configuração experimental

Para testar o recetor, utilizámos o hotspot de um telemóvel Redmi Note 12, ao qual ligámos o computador.

Através do seguinte comando no terminal:

```powershell
netsh wlan show interfaces
```

identificámos que a rede utilizava a norma IEEE 802.11n e o canal 6 da banda de 2.4 GHz, correspondente a uma frequência central de 2.437 GHz.

![Configuração da rede Wi-Fi](../prints/week8/hotspot_configuration.png)

*Figura 2 - Identificação dos parâmetros da rede Wi-Fi.*

Com base nesta informação, configurámos o PlutoSDR Source e o WiFi Frame Equalizer.

| Parâmetro | Valor |
|---|---|
| LO Frequency | 2437 MHz |
| Sample Rate | 20 MS/s |
| RF Bandwidth configurada | 20 MHz |
| Buffer Size | 32768 |
| NWin | 48 |
| Threshold | 0.8 |
| Min Plateau | 16 |
| Sync Length | 320 |
| Delay | 320 |
| Equalization Algorithm | LS |

## Resultados

Ao executar o circuito, conseguimos receber e descodificar tramas Wi-Fi reais.

O bloco WiFi Parse MAC permitiu interpretar os campos do cabeçalho MAC, enquanto o Message Debug apresentou no terminal diferentes informações sobre as tramas recebidas, como o tipo, o subtipo, o SNR estimado, a codificação e o desvio de frequência.

### Block ACK

![Block ACK](../prints/week8/block_ack.png)

*Figura 3 - Receção e descodificação de uma trama Block ACK.*

Na Figura 3, é possível identificar uma trama do tipo Control e do subtipo Block ACK.

Uma trama Block ACK (Block Acknowledgement) permite confirmar a receção de várias tramas através de uma única mensagem de confirmação.

Neste caso, foi obtido um SNR estimado de 30.23 dB e um desvio de frequência de aproximadamente -8000.23 Hz.

### QoS Null

![QoS Null](../prints/week8/Qos_null.png)

*Figura 4 - Receção e descodificação de uma trama QoS Null.*

Na Figura 4, é possível identificar uma trama do tipo Data e do subtipo QoS Null.

Apesar de pertencer à categoria Data, uma trama QoS Null não transporta dados de aplicações, podendo ser utilizada para sinalizar informações relacionadas com a gestão da comunicação e a poupança de energia.

Neste caso, foi obtido um SNR estimado de 16.65 dB e um desvio de frequência de aproximadamente -8824.82 Hz.

Durante os testes, o MAC Frame Counter continuou a registar novas tramas válidas, tendo atingido oito tramas numa das execuções.

A execução foi interrompida manualmente, pelo que este valor corresponde apenas ao número de tramas recebidas até ao momento da interrupção e não ao limite de receção do circuito.

## Overflows

Durante a execução, observámos a ocorrência de overflows, representados pela letra `O` no terminal do GNU Radio.

Estes indicam que o sistema não consegue acompanhar continuamente a aquisição das amostras, podendo ocorrer perda de informação.

Este problema pode estar associado a dois fatores:

- Limitações na transferência de amostras entre o ADALM-Pluto e o computador através da interface USB 2.0.
- Carga computacional associada ao processamento das amostras em tempo real.

Considerando 16 bits para cada componente I e Q, uma frequência de amostragem de 20 MS/s corresponde a um débito de 80 MB/s, superior ao limite teórico de 60 MB/s da interface USB 2.0.

Apesar da ocorrência de overflows, foi possível receber e descodificar diferentes tipos de tramas MAC válidas.

## Conclusão

Foi possível adaptar o recetor desenvolvido nas semanas anteriores para a receção de sinais Wi-Fi pelo ar, demonstrando inicialmente a sua interoperabilidade com um dispositivo real através de tramas compatíveis com o formato OFDM legacy.

A identificação de diferentes tipos de tramas MAC permitiu verificar o funcionamento da cadeia de processamento, desde a aquisição das amostras até à descodificação das tramas.

No entanto, a ocorrência de overflows continua a representar uma limitação do sistema.

Numa próxima etapa, pretendemos otimizar o processamento do recetor e avaliar o seu desempenho, tendo em consideração as limitações identificadas no artigo e durante os testes experimentais.

## Referência

- B. Bloessl, M. Segata, C. Sommer e F. Dressler, [An IEEE 802.11a/g/p OFDM Receiver for GNU Radio](https://doi.org/10.1145/2491246.2491248), 2013.
- Secção 3 — Interoperability.

## Utilização de IA

O ChatGPT foi utilizado como apoio na resolução de problemas, interpretação dos resultados e organização da documentação.
