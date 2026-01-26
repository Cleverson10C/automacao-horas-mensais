import os
import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime

PLANILHA = "Horas_mensais_funcionários.xlsx"
PASTA_SAIDA = "graficos"


def normalizar_percentual(valor):
    try:
        if pd.isna(valor):
            return 0.0
        valor = str(valor).replace('%', '').replace(',', '.').strip()
        return float(valor)
    except ValueError:
        return 0.0


def cor_por_desempenho(percentual):
    if percentual < 70:
        return "#e74c3c"   # 🔴 Vermelho
    elif percentual < 90:
        return "#f1c40f"   # 🟡 Amarelo
    else:
        return "#2ecc71"   # 🟢 Verde


def gerar_grafico_por_mes(mes, df, ano_atual):
    funcionarios = df["Funcionário"].astype(str).tolist()
    horas = df["Horas"].astype(float).tolist()
    percentuais = [normalizar_percentual(p) for p in df["Percentual"]]

    if not funcionarios:
        print(f"Nenhum dado encontrado para {mes}")
        return

    # Ordena do maior para o menor
    dados = list(zip(funcionarios, horas, percentuais))
    dados.sort(key=lambda x: x[1], reverse=True)
    funcionarios, horas, percentuais = zip(*dados)

    cores = [cor_por_desempenho(p) for p in percentuais]

    # Gráfico
    plt.figure(figsize=(10, 7))
    ax = plt.gca()
    ax.set_facecolor("white")

    barras = plt.barh(funcionarios, horas, color=cores, edgecolor="black")

    # Inverte eixo Y para maior no topo
    ax.invert_yaxis()

    # Rótulos
    for barra, hora, perc in zip(barras, horas, percentuais):
        plt.text(
            barra.get_width() + 2,
            barra.get_y() + barra.get_height() / 2,
            f"{hora:.0f}h ({perc:.0f}%)",
            va="center",
            ha="left",
            fontsize=11,
            fontweight="bold"
        )

    # Linha de referência
    plt.axvline(
        x=240,
        color="black",
        linestyle="--",
        linewidth=2,
        label="Meta referência (240h)"
    )

    # Legenda manual
    legenda = [
        plt.Line2D([0], [0], color="#2ecc71", lw=6, label="≥ 90%"),
        plt.Line2D([0], [0], color="#f1c40f", lw=6, label="70% – 89%"),
        plt.Line2D([0], [0], color="#e74c3c", lw=6, label="< 70%"),
    ]
    plt.legend(handles=legenda, title="Desempenho", loc="lower right")

    # Estética
    plt.title(f"Horas Trabalhadas - {mes} {ano_atual}", fontsize=18, fontweight="bold")
    plt.xlabel("Horas", fontsize=14, fontweight="bold")
    plt.ylabel("Funcionários", fontsize=14, fontweight="bold")
    plt.grid(False)
    plt.tight_layout()

    # Salva
    os.makedirs(PASTA_SAIDA, exist_ok=True)
    arquivo = os.path.join(PASTA_SAIDA, f"grafico_{mes.lower()}.png")
    plt.savefig(arquivo, dpi=300, bbox_inches="tight")
    plt.close()

    print(f"✅ Gráfico gerado: {arquivo}")


def gerar_graficos_automaticamente():
    if not os.path.exists(PLANILHA):
        raise FileNotFoundError("Planilha não encontrada.")

    ano_atual = datetime.now().year
    xls = pd.ExcelFile(PLANILHA)

    for mes in xls.sheet_names:
        df = pd.read_excel(PLANILHA, sheet_name=mes)
        gerar_grafico_por_mes(mes, df, ano_atual)


if __name__ == "__main__":
    gerar_graficos_automaticamente()
