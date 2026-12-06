# Recetor final com ADALM-Pluto

O circuito recebe o sinal do Pluto, identifica as tramas OFDM e verifica o CRC no **WiFi Decode MAC**. O contador guarda uma linha por trama válida num CSV. Ao mudar o equalizador na janela do recetor, começa um novo ficheiro. [Circuito GNU Radio](week8_final_pluto.grc) · [Configuração e arquitetura](https://github.com/Mariapeixoto12/SDR-project/wiki/Final-Receiver-Implementation)

### Correr com o Pluto

1. Abrir o circuito no GNU Radio Companion. O campo **IIO context URI** vazio usa a procura automática do Pluto. Para escolher uma ligação USB específica, executar `iio_info -s` e copiar o respetivo URI para o bloco **PlutoSDR Source**.
2. Indicar a frequência do canal no **PlutoSDR Source** e no **WiFi Frame Equalizer**. O circuito está preparado para o canal 6, a 2437 MHz, com 20 MS/s configurados.
3. Executar com **F6**. A janela mostra a autocorrelação e permite escolher LS, LMS, COMB ou STA. Terminar a execução para fechar o CSV.

### Ver as tramas no Wireshark

O bloco **Socket PDU** está desligado por defeito. Para a demonstração, selecionar esse bloco no GRC e premir **E**. No Wireshark, abrir **UDP Listener remote capture**, escolher a porta `5555` e o tipo de payload `wlan_withoutfcs`. Iniciar a captura antes de executar o circuito. O Wireshark recebe as tramas no próprio computador depois de o recetor verificar e retirar o FCS.

Testámos o percurso com a gravação controlada de 20 tramas em 64-QAM. Substituímos a entrada do Pluto pelo ficheiro e mantivemos a restante cadeia. O contador registou 20 tramas e o Wireshark recebeu as 20, com números de sequência de 0 a 19. A captura contém apenas o tráfego gerado para o ensaio. [Sinal usado](../enhancements/frame_generation_sync/64qam_1500bytes_padded.bin) · [Abrir a captura no Wireshark](results/wireshark_replay_64qam.pcap)

### Reproduzir os gráficos

A partir da raiz do projeto, o comando seguinte lê o CSV usado na Wiki e guarda os gráficos e o `summary.csv` em `final_version/results/plots/`.

```bash
python final_version/analyze_results.py final_version/results/receiver_LMS_20261206_155547_120018.csv
```

Neste registo com LMS, o recetor contou oito tramas válidas e estimou um SNR médio de 23,61 dB. Ao correr o script sem argumentos, este escolhe a captura mais recente pela data no nome do CSV. [Gráficos desse registo](results/plots/receiver_LMS_20261206_155547_120018) · [Resultados e limitações](https://github.com/Mariapeixoto12/SDR-project/wiki/Final-Receiver-Results)
