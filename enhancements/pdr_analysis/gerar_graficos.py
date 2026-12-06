import csv
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter


RESULTADOS = Path(__file__).resolve().parent / "results"


def desenhar(nome, legenda, titulo):
    curvas = {}
    with (RESULTADOS / f"{nome}.csv").open(encoding="utf-8-sig", newline="") as ficheiro:
        for linha in csv.DictReader(ficheiro):
            if linha["snr_alvo_db"] == "Sem ruído":
                continue
            snr = float(linha["snr_alvo_db"])
            pdr = int(linha["validas_unicas"]) / int(linha["enviadas"])
            curvas.setdefault(linha[legenda], []).append((snr, pdr))

    fig, eixo = plt.subplots(figsize=(8, 4.5), layout="constrained")
    for rotulo, pontos in curvas.items():
        snr, pdr = zip(*sorted(pontos))
        eixo.plot(snr, pdr, marker="o", label=rotulo)
    eixo.set(title=titulo, xlabel="SNR introduzido no canal (dB)", ylabel="PDR")
    eixo.yaxis.set_major_formatter(PercentFormatter(xmax=1, decimals=0))
    eixo.set_xticks(sorted({snr for pontos in curvas.values() for snr, _ in pontos}))
    eixo.set_ylim(-0.04, 1.05)
    eixo.grid(alpha=0.25)
    eixo.legend()
    fig.savefig(RESULTADOS / f"{nome}.png", dpi=160)
    plt.close(fig)


if __name__ == "__main__":
    desenhar("pdr_20_tramas", "modulacao", "PDR por modulação · LS · 20 tramas de 100 bytes")
    desenhar("pdr_equalizadores", "equalizador", "PDR por equalizador · 64-QAM 2/3 · 20 tramas de 100 bytes")
