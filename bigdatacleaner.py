import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df = pd.read_csv("ecombigdata.csv")

df.columns = df.columns.str.strip()

df["pais_cliente"] = df["pais_cliente"].str.strip().str.upper()
df["pais_cliente"] = df["pais_cliente"].replace({"PORTUGAL": "PT", "SPAIN": "ES", "ESPAÑA": "ES"})

df.loc[(df["avaliacao_cliente"] < 0.5) | (df["avaliacao_cliente"] > 5), "avaliacao_cliente"] = np.nan

df["categoria"] = df["categoria"].str.strip().str.title()

media_avaliacoes = df["avaliacao_cliente"].mean()
df["avaliacao_cliente"] = df["avaliacao_cliente"].fillna(media_avaliacoes)

df["faturacao_total"] = df["preco_unitario"] * df["quantidade"]

df_financeiro = df[(df["faturacao_total"] > 0)& (df["quantidade"] > 0)].copy()

relatorio_categoria = df.groupby("categoria").agg({
    "faturacao_total": "sum",
    "avaliacao_cliente": "mean"
}).reset_index()

relatorio_categoria = relatorio_categoria.sort_values(by="faturacao_total", ascending=False)

print("\n" + "="*65)
print("     E-COMM METRICS REPORT | 100K TRANSACTIONS PROCESSED     ")
print("="*65)

df_visual = relatorio_categoria.copy()
df_visual["faturacao_total"] = df_visual["faturacao_total"].apply(lambda x: f"€ {x:,.2f}")
df_visual["avaliacao_cliente"] = df_visual["avaliacao_cliente"].apply(lambda x: f"{x:.2f}")

df_visual.columns = ["Categoria", "Faturação Total", "Avaliação Média"]

print(df_visual.to_string(index=False))
print("\n")

plt.figure(figsize=(10,6))

barras = plt.barh(relatorio_categoria["categoria"], relatorio_categoria["faturacao_total"], color="#2c3e50")
barras[0].set_color("#1a73e8")

plt.xlabel("Faturação Total (€)", fontsize=10)
plt.title("Faturação Total por Categoria", fontsize=12, fontweight="bold", pad=15)
plt.gca().invert_yaxis()
plt.grid(axis="x", linestyle=":", alpha=0.6)
plt.tight_layout()

plt.show()