import sqlite3
from pathlib import Path

import pandas as pd

PASTA_DADOS = Path("data")

con = sqlite3.connect(PASTA_DADOS / "olist.db")

for arquivo in PASTA_DADOS.glob("*.csv"):
    tabela = arquivo.stem.replace("olist_", "").replace("_dataset", "")
    dados = pd.read_csv(arquivo)
    dados.to_sql(tabela, con, if_exists="replace", index=False)
    print(f"{tabela}: {len(dados)} linhas")

con.close()
print("Banco criado!")