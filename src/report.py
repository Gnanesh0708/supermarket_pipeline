import pandas as pd
from utils import get_db_conn, SQL_DIR, OUT_DIR

def generate_report():
    with open(SQL_DIR / "report_example.sql", "r", encoding="utf-8") as f:
        query = f.read()

    with get_db_conn() as conn:
        df = pd.read_sql(query, conn)

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    out = OUT_DIR / "report.csv"
    df.to_csv(out, index=False)
    print(f"Report saved: {out}")
    return df