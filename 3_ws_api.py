import yfinance as yf
import pandas as pd
import warnings

warnings.filterwarnings("ignore")

dados_apple = yf.download("AAPL", period="1mo")

maximo = dados_apple[("Close", "AAPL")].max()
media_volume = dados_apple[("Volume", "AAPL")].mean()

tabela_metricas = pd.DataFrame(
    data={
        "Métrica": ["Preço Máximo de Fecho (30d)", "Volume Médio 1d"],
        "Valor": [f"$ {maximo:.2f}", f"{media_volume:,.0f} ações"]
    }
)

print("\n" * 3)
print("=" * 55)
print("                  AAPL - MARKET INTEL          ")
print("=" * 55)

print(tabela_metricas)

print("=" * 55)