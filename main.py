import os
import pandas as pd
import matplotlib.pyplot as plt
import mplcursors
import squarify
import tkinter as tk
from tkinter import ttk, messagebox

def carregar_dados(caminho):
    df = pd.read_csv(caminho, sep=",", encoding="utf-8", low_memory=False)
    return df

def tratar_dados(df):
    df = df.dropna(how="all")
    df = df.loc[:, ~df.columns.str.contains("Unnamed")]
    for col in df.columns:
        df[col] = pd.to_numeric(df[col], errors="ignore")
    return df

def filtrar_anos(df):
    colunas_medias = [c for c in df.columns if c.startswith("MED_")]
    anos_validos = [c for c in colunas_medias if 2018 <= int(c.replace("MED_", "")) <= 2021]
    return anos_validos

def grafico_linha(df):
    anos_cols = filtrar_anos(df)
    anos = [int(a.replace("MED_", "")) for a in anos_cols]
    valores = df[anos_cols].mean().values

    plt.figure(figsize=(12, 6))
    linha, = plt.plot(anos, valores, marker="o", linewidth=2)
    plt.title("Turbidez Média – Linha (2018–2021)")
    plt.xlabel("Ano")
    plt.ylabel("Turbidez Média")
    plt.grid(True)

    mplcursors.cursor(linha, hover=True)
    plt.tight_layout()
    plt.show()

def grafico_pizza(df):
    anos_cols = filtrar_anos(df)
    anos = [int(a.replace("MED_", "")) for a in anos_cols]
    valores = df[anos_cols].mean().values

    plt.figure(figsize=(8, 8))
    plt.pie(valores,
            labels=anos,
            autopct="%1.1f%%",
            wedgeprops={"linewidth": 2, "edgecolor": "white"},
            pctdistance=0.75)
    plt.title("Distribuição da Turbidez Média – Pizza (2018–2021)")
    plt.tight_layout()
    plt.show()

def grafico_barras(df):
    anos_cols = filtrar_anos(df)
    anos = [int(a.replace("MED_", "")) for a in anos_cols]
    valores = df[anos_cols].mean().values

    plt.figure(figsize=(10, 6))
    barras = plt.bar(anos, valores)
    plt.title("Turbidez Média – Barras (2018–2021)")
    plt.xlabel("Ano")
    plt.ylabel("Turbidez Média")

    mplcursors.cursor(barras, hover=True)
    plt.tight_layout()
    plt.show()

def grafico_treemap(df):
    anos_cols = filtrar_anos(df)
    anos = [int(a.replace("MED_", "")) for a in anos_cols]
    valores = df[anos_cols].mean().values

    plt.figure(figsize=(12, 6))
    squarify.plot(sizes=valores, label=anos, alpha=0.8)
    plt.title("Turbidez Média – Treemap (2018–2021)")
    plt.axis("off")
    plt.tight_layout()
    plt.show()

# ----------------------------
# INTERFACE GRÁFICA
# ----------------------------

def abrir_interface(df):
    janela = tk.Tk()
    janela.title("Painel de Visualização de Dados (2018–2021)")
    janela.geometry("400x370")

    titulo = tk.Label(janela, text="Selecione o Gráfico", font=("Arial", 16))
    titulo.pack(pady=10)

    estilo = ttk.Style()
    estilo.configure("TButton", font=("Arial", 12), padding=6)

    ttk.Button(janela, text="Linha Interativa", command=lambda: grafico_linha(df)).pack(fill="x", padx=40, pady=10)
    ttk.Button(janela, text="Pizza", command=lambda: grafico_pizza(df)).pack(fill="x", padx=40, pady=10)
    ttk.Button(janela, text="Barras", command=lambda: grafico_barras(df)).pack(fill="x", padx=40, pady=10)
    ttk.Button(janela, text="Treemap", command=lambda: grafico_treemap(df)).pack(fill="x", padx=40, pady=10)

    janela.mainloop()

def main():
    caminho_entrada = "dados.csv"
    caminho_saida = "dados_tratados.xlsx"

    if os.path.exists(caminho_saida):
        df = pd.read_excel(caminho_saida)
        print("Arquivo tratado já existe. Pulando tratamento.")
    else:
        df_original = carregar_dados(caminho_entrada)
        df_tratado = tratar_dados(df_original)
        df_tratado.to_excel(caminho_saida, index=False)
        df = df_tratado
        print("Tratamento salvo como dados_tratados.xlsx")

    abrir_interface(df)

if __name__ == "__main__":
    main()
