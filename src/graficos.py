import sqlite3
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

con = sqlite3.connect("data/olist.db")


def consultar(nome):
    return pd.read_sql(Path(f"sql/{nome}.sql").read_text(encoding="utf-8"), con)


mensal = consultar("01_faturamento_mensal")
mensal = mensal[mensal["mes"] >= "2017-01"]

plt.figure(figsize=(12, 5))
plt.plot(mensal["mes"], mensal["faturamento"] / 1000, marker="o")
plt.title("Faturamento mensal (R$ mil)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("images/faturamento_mensal.png")
plt.close()

categorias = consultar("02_top_categorias").sort_values("faturamento")

plt.figure(figsize=(10, 6))
plt.barh(categorias["categoria"], categorias["faturamento"] / 1000)
plt.title("Top 10 categorias por faturamento (R$ mil)")
plt.tight_layout()
plt.savefig("images/top_categorias.png")
plt.close()

con.close()
print("Gráficos salvos em images/")