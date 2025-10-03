from utils import get_db_conn, SQL_DIR

def init_db():
    with open(SQL_DIR / "ddl_dims_fact.sql", "r", encoding="utf-8") as f:
        ddl = f.read()
    with get_db_conn() as conn:
        conn.executescript(ddl)

def truncate_all():
    with get_db_conn() as conn:
        conn.execute("DELETE FROM fact_sales;")
        conn.execute("DELETE FROM dim_store;")
        conn.execute("DELETE FROM dim_product;")
        conn.commit()

def load_table(df, table_name: str):
    with get_db_conn() as conn:
        df.to_sql(table_name, conn, if_exists="append", index=False)