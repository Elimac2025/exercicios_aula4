from tkinter import Tk, filedialog

import pandas as pd
import plotly.express as px

# ===== Exercício 1 - Importação e exploração =====
# Abre uma janela para selecionar o arquivo usinagem.csv
janela = Tk()
janela.withdraw()
janela.attributes("-topmost", True)
caminho = filedialog.askopenfilename(
    title="Selecione o usinagem.csv", filetypes=[("Arquivos CSV", "*.csv")]
)
janela.destroy()

if not caminho:
    raise SystemExit("Nenhum arquivo selecionado.")

df = pd.read_csv(caminho)

print("\n--- 10 primeiros registros ---")
print(df.head(10))
print("\nLinhas e colunas:", df.shape)
print("\n--- Tipos de dados ---")
df.info()
print("\n--- Valores nulos ---")
print(df.isnull().sum())
print("\n--- Resumo estatístico ---")
print(df.describe())

# ===== Exercício 2 - Indicadores de produção =====
produzidas = df["pecas_produzidas"].sum()
defeituosas = df["pecas_defeituosas"].sum()

print("\n--- Indicadores industriais ---")
print(f"Temperatura média: {df['temperatura_c'].mean():.2f} °C")
print(f"Rotação média: {df['rotacao_rpm'].mean():.2f} rpm")
print(f"Tempo médio de ciclo: {df['tempo_ciclo_min'].mean():.2f} min")
print(f"Temperatura máxima: {df['temperatura_c'].max():.2f} °C")
print(f"Peças produzidas: {produzidas}")
print(f"Peças defeituosas: {defeituosas}")
print(f"Peças aprovadas: {produzidas - defeituosas}")
print(f"Percentual de defeituosas: {defeituosas / produzidas * 100:.2f}%")

# ===== Exercício 3 - Produtividade por máquina =====
por_maquina = df.groupby("maquina", as_index=False)["pecas_produzidas"].sum()
print("\n--- Produção por máquina ---")
print(por_maquina.to_string(index=False))

maior = por_maquina.loc[por_maquina["pecas_produzidas"].idxmax()]
print(f"Maior produção: {maior['maquina']} ({maior['pecas_produzidas']} peças)")

px.bar(
    por_maquina, x="maquina", y="pecas_produzidas", color="maquina", text_auto=True,
    title="Produção total por máquina CNC",
    labels={"maquina": "Máquina", "pecas_produzidas": "Peças produzidas"}
).show()

# ===== Exercício 4 - Produção por turno =====
por_turno = df.groupby("turno", as_index=False)[["pecas_produzidas", "pecas_defeituosas"]].sum()
por_turno["percentual_defeitos"] = (
    por_turno["pecas_defeituosas"] / por_turno["pecas_produzidas"] * 100
).round(2)
print("\n--- Produção por turno ---")
print(por_turno.to_string(index=False))

menor = por_turno.loc[por_turno["percentual_defeitos"].idxmin()]
print(f"Menor taxa de defeitos: {menor['turno']} ({menor['percentual_defeitos']}%)")

fig = px.pie(
    por_turno, names="turno", values="pecas_produzidas",
    title="Distribuição da produção por turno"
)
fig.update_traces(textinfo="label+percent+value")
fig.show()

# ===== Exercício 5 - Rotação x temperatura =====
correlacao = df["rotacao_rpm"].corr(df["temperatura_c"])
print(f"\nCorrelação entre rotação e temperatura: {correlacao:.3f}")

px.scatter(
    df, x="rotacao_rpm", y="temperatura_c", color="maquina",
    hover_data=["material", "turno"],
    title="Velocidade de rotação x temperatura de operação",
    labels={"rotacao_rpm": "Rotação (rpm)", "temperatura_c": "Temperatura (°C)", "maquina": "Máquina"}
).show()