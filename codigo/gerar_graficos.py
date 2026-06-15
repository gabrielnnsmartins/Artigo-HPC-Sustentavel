from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
DADOS = ROOT / "dados"
FIGURAS = ROOT / "figuras"
FIGURAS.mkdir(exist_ok=True)


def gerar_grafico_consumo():
    df = pd.read_csv(DADOS / "consumo_datacenters.csv")

    plt.figure()
    plt.bar(df["ano"].astype(str), df["consumo_twh"])
    plt.title("Consumo global de eletricidade por data centers")
    plt.xlabel("Ano")
    plt.ylabel("Consumo (TWh)")
    plt.tight_layout()
    plt.savefig(FIGURAS / "consumo_datacenters.png", dpi=300)
    plt.close()


def gerar_grafico_eficiencia():
    df = pd.read_csv(DADOS / "eficiencia_green500.csv")

    plt.figure()
    plt.bar(df["sistema"], df["eficiencia_gflops_w"])
    plt.title("Eficiência energética de sistemas Green500")
    plt.xlabel("Sistema")
    plt.ylabel("Eficiência (GFlops/Watt)")
    plt.xticks(rotation=20, ha="right")
    plt.tight_layout()
    plt.savefig(FIGURAS / "eficiencia_hpc.png", dpi=300)
    plt.close()


if __name__ == "__main__":
    gerar_grafico_consumo()
    gerar_grafico_eficiencia()
    print("Gráficos gerados em:", FIGURAS)
