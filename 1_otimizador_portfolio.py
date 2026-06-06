import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

dados_ativos = {
    "Ativo": ["Tech Growth Equity", "Emerging Markets Bond", "S&P 500 Index Fund", "Corporate High Yield Bond"],
    "Tipo": ["Equity", "Bond", "Equity", "Bond"],
    "Capital_Investido_EUR": [150000, 80000, 250000, 950000],
    "Retorno_Bruto_Percentual": [0.12, 0.05, 0.09, 0.04]
}

df_portfolio = pd.DataFrame(dados_ativos);

taxa_gestao = 0.02;

df_portfolio["Rendimento_Bruto"] = df_portfolio["Capital_Investido_EUR"] * df_portfolio["Retorno_Bruto_Percentual"];
df_portfolio["Custos_Gestao"] = df_portfolio["Capital_Investido_EUR"] * taxa_gestao;

df_portfolio["Rendimento_Liquido"] = df_portfolio["Rendimento_Bruto"] - df_portfolio["Custos_Gestao"];

df_filtrado = df_portfolio[df_portfolio["Rendimento_Liquido"] > 6000].copy();

print("\n" + "="*67);
print("                     Análise de Portfólio     ");
print("="*67);

df_visual = df_filtrado[["Ativo", "Tipo", "Capital_Investido_EUR", "Rendimento_Liquido"]].copy();
df_visual["Capital_Investido_EUR"] = df_visual["Capital_Investido_EUR"].apply(lambda x: f"€ {x:,.2f}");
df_visual["Rendimento_Liquido"] = df_visual["Rendimento_Liquido"].apply(lambda x: f"€ {x:,.2f}");

df_visual.columns = ["Ativo", "Categoria", "Capital Alocado", "Retorno Líquido"];

print(df_visual.to_string(index=False));

print("="*67);
print("                Posições com Retorno Líquido > €6k.");
print("="*67 + "\n");

plt.figure(figsize=(6, 5))

cores = ['#1a73e8', '#34a853', '#fbbc05']

plt.pie(
    df_filtrado["Rendimento_Liquido"], 
    labels=df_filtrado["Ativo"], 
    autopct='%1.1f%%',       
    startangle=90,         
    colors=cores, 
    pctdistance=0.75,       
    textprops={"fontsize": 10, "weight": "bold"}
)

circulo_centro = plt.Circle((0,0), 0.50, fc="white")
fig = plt.gcf()
fig.gca().add_artist(circulo_centro)

plt.title("Distribuição de Retornos Líquidos do Fundo (> €6k)", fontsize=12, fontweight="bold", pad=20)
plt.tight_layout()

plt.show()