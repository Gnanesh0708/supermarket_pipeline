# Entry point to orchestrate the whole pipeline.
import sys
from pathlib import Path
import pandas as pd
from dotenv import load_dotenv

load_dotenv()

# Ensure local imports work when running as a script
THIS_DIR = Path(__file__).resolve().parent
if str(THIS_DIR) not in sys.path:
    sys.path.append(str(THIS_DIR))

from utils import RAW_DIR, DATA_DIR
from extract import download_dataset
from transform import build_dimensions, build_fact
from load import init_db, truncate_all, load_table
from report import generate_report


def main():
    # 1) Extract
    csv_path = download_dataset()  # uses Kaggle API; reuse if already present
    df = pd.read_csv(csv_path)

    # 2) Initialize schema (idempotent)
    init_db()
    truncate_all()  # clean load for repeatable demo

    # 3) Transform
    dim_store, dim_product = build_dimensions(df)
    fact_sales = build_fact(df, dim_store, dim_product)

    # 3a) Save staging layer
    staging_dir = DATA_DIR / "staging"
    staging_dir.mkdir(parents=True, exist_ok=True)
    dim_store.to_csv(staging_dir / "dim_store.csv", index=False)
    dim_product.to_csv(staging_dir / "dim_product.csv", index=False)
    fact_sales.to_csv(staging_dir / "fact_sales.csv", index=False)
    print(f"Staging files saved to {staging_dir}")

    # 4) Load into SQLite
    load_table(dim_store, "dim_store")
    load_table(dim_product, "dim_product")
    load_table(fact_sales, "fact_sales")

    # 5) Report
    report_df = generate_report()
    print(report_df.head(10))


if __name__ == "__main__":
    main()