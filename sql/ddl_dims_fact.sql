CREATE TABLE IF NOT EXISTS dim_store (
  store_key INTEGER PRIMARY KEY,
  Branch    TEXT NOT NULL,
  City      TEXT NOT NULL,
  UNIQUE(Branch, City)
);

CREATE TABLE IF NOT EXISTS dim_product (
  product_key  INTEGER PRIMARY KEY,
  product_line TEXT NOT NULL,
  UNIQUE(product_line)
);

CREATE TABLE IF NOT EXISTS fact_sales (
  sale_id      TEXT PRIMARY KEY,
  invoice_id   TEXT NOT NULL,
  sale_date    DATE NOT NULL,
  sale_time    TEXT,
  customer_type TEXT,
  gender       TEXT,
  payment      TEXT,
  unit_price   REAL,
  quantity     INTEGER,
  cogs         REAL,
  tax          REAL,
  total        REAL,
  gross_income REAL,
  rating       REAL,
  store_key    INTEGER NOT NULL REFERENCES dim_store(store_key),
  product_key  INTEGER NOT NULL REFERENCES dim_product(product_key)
);

CREATE INDEX IF NOT EXISTS ix_fact_store_date ON fact_sales(store_key, sale_date);
CREATE INDEX IF NOT EXISTS ix_fact_prod_date  ON fact_sales(product_key, sale_date);