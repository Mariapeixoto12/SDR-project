# Packet Delivery Ratio

O PDR é a percentagem de tramas enviadas que o recetor consegue recuperar. Se enviarmos 20 e 7 passarem na verificação de CRC do WiFi Decode MAC, o PDR é `7 ÷ 20 × 100 = 35%`.

## Primeiro ensaio

O [circuito do PDR](pdr_analysis.grc) é uma cópia do [ensaio de ruído](../equalizer_performance/noise/equalizer_noise_comparison.grc). Lê uma [gravação de 10 tramas 64-QAM](64qam_referencia.bin) uma vez. Ao carregar em **F6**, o circuito termina no fim do ficheiro e escreve `PDR: 10/10 = 100.0%` na consola com `awgn_on = False`. O [CSV desta execução](results/controlo_10_tramas.csv) tem uma linha por trama recuperada.

![Consola do GNU Radio no controlo sem ruído, 10 tramas válidas](results/controlo_consola.png)

Para executar o [Python gerado pelo GNU Radio](pdr_analysis.py), abrir a pasta do ensaio no Radioconda Prompt e correr `python pdr_analysis.py`. Cada execução mostra a contagem na consola. O gráfico abaixo junta os resultados de várias execuções. Se o CSV aparecer todo na coluna A no Excel, importá-lo em **Dados → De Texto/CSV** e escolher **Vírgula** como separador.

## Comparação de modulações

O Controlled Frame Generator gerou gravações de 20 tramas com 100 bytes de payload. A contagem à saída do transmissor OFDM foi confirmada pelas etiquetas `packet_len`. As tramas recebidas foram comparadas com as enviadas e cada uma foi contada uma vez. Sem ruído, chegaram as 20 tramas em todas as modulações. O controlo adicional com 64-QAM e 1500 bytes também deu 20/20. [Circuito do gerador](../frame_generation_sync/wifi_loopback.grc)

Para ajustar o Channel Model, foi medida a potência do sinal na parte ativa das tramas. A potência do ruído foi calculada pela diferença entre as amostras à saída do canal com e sem ruído. O SNR medido ficou a menos de 0,05 dB do alvo, que é o valor usado no gráfico. O `Mean SNR` da consola é a estimativa interna do recetor a partir das tramas recebidas. Foi usada a semente 42 e o equalizador LS para comparar as modulações.

Nos valores de SNR ensaiados, o primeiro resultado de 20/20 foi a 7 dB em BPSK, 10 dB em QPSK, 16 dB em 16-QAM e 22 dB em 64-QAM. As taxas de codificação usadas estão na legenda. [Dados das medições](results/pdr_20_tramas.csv)

![PDR em função do SNR para as quatro modulações](results/pdr_20_tramas.png)

## Comparação de equalizadores

Foi repetido o ensaio com a mesma gravação de 64-QAM 2/3 e as mesmas amostras de ruído para cada SNR. A tabela mostra quantas das 20 tramas passaram na verificação de CRC. [Dados das medições](results/pdr_equalizadores.csv)

| SNR alvo | LS | LMS | COMB | STA |
|---|---:|---:|---:|---:|
| 18 dB | 0 | 0 | 12 | 11 |
| 19 dB | 7 | 5 | 18 | 17 |
| 20 dB | 17 | 12 | 20 | 18 |
| 22 dB | 20 | 18 | 20 | 20 |

O COMB foi o primeiro dos quatro a recuperar as 20 tramas, a 20 dB. Cada ponto usa 20 tramas e uma realização de ruído.

As capturas da consola mostram a repetição do ensaio com 64-QAM a 19 dB. Chegaram [7/20 com LS](results/ls_19db_consola.png) e [18/20 com COMB](results/comb_19db_consola.png).

![Comparação de PDR para 64-QAM com quatro equalizadores](results/pdr_equalizadores.png)

O programa [gerar_graficos.py](gerar_graficos.py) lê os dois CSV de medições e volta a criar os dois gráficos com `python gerar_graficos.py` na pasta do ensaio.

## Repetir o ensaio de 19 dB

1. No **File Source**, selecionar [`signals/64qam_100bytes_20.bin`](signals/64qam_100bytes_20.bin). Colocar `tramas_enviadas = 20` e `signal_power = 0.986888735`.
2. Colocar `awgn_on = True` e `snr_db = 19`. Correr com **F6**. Com LS, a consola deu `PDR: 7/20 = 35.0%`.
3. Para testar COMB, colocar `ieee802_11.COMB` no algoritmo do **WiFi Frame Equalizer** e escrever `"COMB"` no campo **Equalizer** do contador para que o CSV tenha o nome certo. O ensaio deu `PDR: 18/20 = 90.0%`.

Para trocar a modulação, selecionar a gravação correspondente na pasta `signals` e copiar a sua potência. [Gravações e potências](results/sinais_20_tramas.csv)
