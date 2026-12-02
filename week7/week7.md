# Week 7 - Descodificação do payload

## Blocos acrescentados

Partimos do circuito da Week 6 e acrescentámos os blocos **WiFi Decode MAC**, **WiFi Parse MAC** e **Message Debug**, para estudar a descodificação da trama descrita na secção 2.8 do artigo.

O **WiFi Decode MAC** recupera os bits transmitidos e verifica a integridade da trama através do CRC. O **WiFi Parse MAC** interpreta o cabeçalho MAC, enquanto o **Message Debug** permite observar o resultado na consola.

![Blocos acrescentados na Week 7](../prints/week7/diagrama_week7.png)

*Figura 1 - Blocos acrescentados para a descodificação e interpretação da trama.*

O circuito está disponível em [WEEK7.grc](WEEK7.grc) e o Python gerado em [WEEK7.py](WEEK7.py).

## Processamento da trama

Segundo a secção 2.8 do artigo, a descodificação envolve **desmodulação, deinterleaving, descodificação convolucional e descrambling**. A implementação atual inclui também a verificação CRC antes de entregar a trama.

### Desmodulação

Cada símbolo OFDM contém 64 subportadoras, das quais **48 transportam dados**, quatro são pilotos e as restantes correspondem à posição DC e às guardas. Por isso, o WiFi Decode MAC recebe um vetor de **48 decisões por símbolo OFDM**.

Na implementação atual, a desmodulação é parcialmente realizada no **WiFi Frame Equalizer**, através da função `decision_maker()`, que associa cada ponto complexo equalizado ao símbolo de constelação mais próximo. O Decode MAC converte posteriormente essas decisões em bits, de acordo com a modulação utilizada.

| Modulação | Bits por subportadora | Bits codificados por símbolo OFDM |
|---|---:|---:|
| BPSK | 1 | 48 |
| QPSK | 2 | 96 |
| 16-QAM | 4 | 192 |
| 64-QAM | 6 | 288 |

Não podemos alterar arbitrariamente os 48 símbolos, pois este número resulta da estrutura IEEE 802.11a/g/p. Uma alteração exigiria adaptar também os restantes blocos da cadeia de receção. Já o número de pontos mostrado num gráfico pode ser alterado sem modificar a descodificação.

[Código da decisão de constelação](https://github.com/bastibl/gr-ieee802-11/blob/maint-3.10/lib/equalizer/ls.cc)

### Deinterleaving e descodificação convolucional

No transmissor, o *interleaving* reorganiza os bits codificados para distribuir erros que poderiam ocorrer consecutivamente durante a transmissão.

O recetor executa a operação inversa, **deinterleaving**, recuperando a ordem dos bits necessária para a descodificação convolucional.

Na função `deinterleave()`, o código utiliza os parâmetros `n_cbps` (bits codificados por símbolo OFDM) e `n_bpsc` (bits por subportadora), calculando duas permutações que determinam as posições dos bits.

Em seguida, o **descodificador Viterbi** recupera a sequência de bits considerando o código convolucional e a taxa de codificação utilizada.

[Código do Decode MAC](https://github.com/bastibl/gr-ieee802-11/blob/maint-3.10/lib/decode_mac.cc)

### Descrambling

O *scrambling* combina os dados com uma sequência pseudoaleatória, reduzindo padrões repetitivos na transmissão. O *descrambling* permite recuperar os dados originais.

O scrambler utiliza um registo de deslocamento de **7 bits**. Embora o estado inicial não seja transmitido explicitamente, o recetor consegue recuperá-lo através dos **primeiros sete bits do campo SERVICE**, que são conhecidos e iguais a zero antes do scrambling.

Na função `descramble()`, esses bits são utilizados para reconstruir o estado inicial e gerar a sequência necessária para recuperar os restantes dados.

Por fim, o Decode MAC verifica o **CRC-32**. As tramas que não passam esta verificação são descartadas.

## Experiência e resultados

Utilizámos a gravação `week5_referencia.bin`, gerada anteriormente através do `wifi_loopback.grc`, que contém tramas com um payload conhecido de dez caracteres `x`.

Mantivemos o **File Source** com `Offset = 0`, `Length = 0` e `Repeat = No`, o Throttle a 10000 amostras/s e o equalizador LS. Executámos o circuito para verificar se os dados eram recuperados corretamente.

Os Tag Debug apresentaram etiquetas `wifi_start` nas saídas do Sync Short e Sync Long. O campo SIGNAL forneceu os seguintes resultados:

| Tag | Valor | Significado |
|---|---:|---|
| `encoding` | 0 | BPSK 1/2 |
| `frame bytes` | 38 | Comprimento da trama, incluindo FCS |

![Resultados das tags SIGNAL](../prints/week7/tag_signal.png)

*Figura 2 - Codificação e comprimento da trama identificados pelo recetor.*

O **Message Debug** apresentou uma PDU de **34 bytes**, cujo conteúdo terminava em dez bytes `78`:

```text
pdu length = 34 bytes

0000: 08 00 00 00 42 42 42 42 42 42 23 23 23 23 23 23
0010: ff ff ff ff ff ff 40 00 78 78 78 78 78 78 78 78
0020: 78 78
```

![PDU recuperada no Message Debug](../prints/week7/pdu_content.png)

*Figura 3 - Conteúdo hexadecimal da trama descodificada.*

O valor `0x78` corresponde ao carácter `x` em ASCII, confirmando a recuperação do payload original `xxxxxxxxxx`.

A diferença entre os 38 bytes indicados pelo SIGNAL e os 34 bytes apresentados corresponde aos **quatro bytes do FCS**, retirados após a verificação CRC. A chegada da PDU ao Message Debug confirma que a trama observada passou esta verificação.

As constelações apresentaram pontos próximos de −1 e +1 à saída do equalizador, como esperado para BPSK.

![Constelações à entrada e à saída do equalizador](../prints/week7/constelaçoes.png)

*Figura 4 - Constelações antes e depois da equalização.*

## Conclusão

Na Week 7, completámos a cadeia de descodificação e verificámos a recuperação de uma trama MAC a partir da gravação de referência. Os resultados confirmaram a identificação do esquema BPSK 1/2, a verificação CRC e a recuperação dos dez caracteres transmitidos.

Esta experiência valida a descodificação do sinal de referência utilizado, ficando a receção de tráfego Wi-Fi real para a Week 8.


## Upgrade - MAC Frame Counter

Acrescentámos um **Embedded Python Block** à saída do WiFi Decode MAC, em paralelo com o WiFi Parse MAC, para contar as tramas que passaram a verificação CRC.

O bloco recebe uma mensagem PDU por cada trama válida e incrementa um contador, sem alterar a cadeia de descodificação original.

Durante o teste com `week5_referencia.bin`, o contador chegou a **7 tramas MAC válidas**, mantendo a recuperação do payload `xxxxxxxxxx`.

![Contador de tramas MAC válidas](../prints/week7/mac_counter.png)

*Figura 5 - Contador de tramas MAC válidas durante a execução.*

O circuito melhorado está disponível em [WEEK7_UPGRADED.grc](../upgrades/week7/WEEK7_UPGRADED.grc).

Esta melhoria facilita a monitorização da descodificação, mas não permite calcular a taxa de erro de tramas (FER), pois não contabiliza as tramas transmitidas.


## Referências

- [Artigo - Secção 2.8, Frame Decoding](https://www.ccs-labs.org/bib/bloessl2013ofdmreceiver/bloessl2013ofdmreceiver.pdf)
- [Código do Decode MAC](https://github.com/bastibl/gr-ieee802-11/blob/maint-3.10/lib/decode_mac.cc)
- [Código do equalizador LS](https://github.com/bastibl/gr-ieee802-11/blob/maint-3.10/lib/equalizer/ls.cc)
- [Código do Parse MAC](https://github.com/bastibl/gr-ieee802-11/blob/maint-3.10/lib/parse_mac.cc)
