import sqlite3
from pathlib import Path

import pandas as pd

con = sqlite3.connect("data/olist.db")

for arquivo in sorted(Path("sql").glob("*.sql")):
    resultado = pd.read_sql(arquivo.read_text(encoding="utf-8"), con)
    print(f"\n{arquivo.stem}")
    print(resultado.to_string(index=False))

con.close()