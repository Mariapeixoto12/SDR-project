# Comparação controlada dos recetores da Week 8

O ensaio usa o mesmo sinal [de referência da Week 5](../../week5/week5_referencia.bin) no [recetor original](https://github.com/Mariapeixoto12/SDR-project/blob/e576e1b09d246b18ff05defec21c5418f34e807e/week8/week8_original.grc), no [otimizado](https://github.com/Mariapeixoto12/SDR-project/blob/e576e1b09d246b18ff05defec21c5418f34e807e/week8/week8_optimized.grc) e numa [variante com somas FIR](week8_estavel.grc). As três versões usaram LS, uma janela de 48 e um limiar de 0,8. A contagem foi feita à saída do WiFi Decode MAC e todas as tramas recuperadas continham a mensagem `xxxxxxxxxx`.

## Resultado

Para medir a taxa de processamento no computador, repetimos as 48 128 amostras 288 vezes. Fizemos cinco execuções por circuito com a mesma entrada, com o Throttle, os gráficos e os registos na consola e em CSV desativados. A mediana usa o tempo de execução do circuito, incluindo a leitura do ficheiro.

| Recetor | Tramas válidas por execução | Tempo mediano | Taxa mediana |
|---|---:|---:|---:|
| Original | 6 624 | 0,933 s | 14,85 MS/s |
| Otimizado, médias móveis | 4 078–4 279 | 1,059 s | 13,09 MS/s |
| Variante, somas FIR | 6 624 | 1,063 s | 13,05 MS/s |

A variante recuperou o mesmo número de tramas que o original em todas as repetições. A taxa mediana ficou próxima da versão com médias móveis. O original foi o mais rápido neste ensaio com ficheiro.

## O que encontrámos no detetor

O circuito otimizado usa a potência de duas janelas para normalizar a autocorrelação. Em aritmética exata, cada soma de potência é sempre maior ou igual a zero. A média móvel vai somando o valor que entra e subtraindo o que sai. Observámos valores ligeiramente negativos nas zonas quase silenciosas, onde se acumulou erro de arredondamento.

Numa passagem pela gravação, observámos uma soma de potência mínima de cerca de `−4,3 × 10⁻⁵`, 343 valores indefinidos na correlação e 33 etiquetas `wifi_start`. Com os FIR de coeficientes unitários e a mesma normalização geométrica, houve 24 etiquetas e 23 tramas válidas, com zero valores indefinidos. Os FIR calculam diretamente a soma de cada janela.

## Repetir a observação no GNU Radio

Na [variante](week8_estavel.grc), desativar o PlutoSDR Source e ativar o File Source e o Throttle que estão no mesmo ramo. O ficheiro da Week 5 já está indicado no File Source. Com a configuração LMS do ficheiro, o contador apresentou 23 tramas BPSK nesse ensaio. Também se pode selecionar [uma referência de 10 tramas 64-QAM](../../enhancements/pdr_analysis/64qam_referencia.bin). [Experiência de PDR](../../enhancements/pdr_analysis/README.md)

## Ver as tramas no Wireshark em direto

O ramo opcional **Socket PDU** liga a saída do Decode MAC a `127.0.0.1:5555` em UDP. Esta ligação envia as tramas ao Wireshark no mesmo computador. Num teste com a referência 64-QAM, o ramo entregou as dez tramas esperadas num socket local.

Na captura abaixo, o Wireshark estava a receber em direto as tramas de controlo do nosso ponto de acesso, encaminhadas por UDP depois da verificação de CRC. O Pluto estava ligado por USB no canal 6 (2437 MHz). A imagem foi guardada com 916 tramas na lista. No fim dos 45,5 segundos, o Decode MAC tinha recuperado 3718 tramas válidas e o Wireshark tinha recebido as 2976 tramas de controlo selecionadas.

![Wireshark em captura ativa das tramas do Pluto](wireshark_pluto_direto.png)

Com 20 MS/s configurados no Pluto, chegaram cerca de 223,1 milhões de amostras ao circuito neste ensaio, uma média de 4,9 MS/s. A consola assinalou `overflows`. O PDR foi medido no ensaio com ficheiro, em que o total de tramas enviadas é conhecido.

1. No PlutoSDR Source, indicar o URI USB devolvido por `iio_info -s`. Configurar a frequência do canal no PlutoSDR Source e no WiFi Frame Equalizer. Neste ensaio usámos 2437 MHz, 20 MS/s e LS.
2. Ativar o **Socket PDU**. No Wireshark, abrir **UDP Listener remote capture** e escolher **Listen port** `5555`, a porta do bloco, e **Payload type** `wlan_withoutfcs`. O Decode MAC já retirou o FCS.
3. Iniciar a captura no Wireshark e carregar em **F6** no GRC. Expandir o cabeçalho IEEE 802.11 de uma trama que apareça.

[Manual do UDP Listener do Wireshark](https://www.wireshark.org/docs/man-pages/udpdump.html)
