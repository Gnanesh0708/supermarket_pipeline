import pandas as pd

def _stable_sorted_unique(df: pd.DataFrame, cols):
    return df[cols].drop_duplicates().sort_values(cols).reset_index(drop=True)

def build_dimensions(df: pd.DataFrame):
    """
    Builds:
      - dim_store(Branch, City, store_key)
      - dim_product(product_line, product_key)
    Keys are deterministic via sorted order.
    """
    # Keep original column casing for Branch/City to match DDL.
    dim_store = _stable_sorted_unique(df, ["Branch", "City"]).copy()
    dim_store["store_key"] = dim_store.index + 1

    dim_product = _stable_sorted_unique(df.rename(columns={"Product line": "product_line"}), ["product_line"]).copy()
    dim_product["product_key"] = dim_product.index + 1

    return dim_store, dim_product

def build_fact(df: pd.DataFrame, dim_store: pd.DataFrame, dim_product: pd.DataFrame):
    """
    Maps dimension keys and returns fact_sales columns ready for load.
    """
    # Normalize essential columns and keep Branch/City for joining to store dim
    df = df.rename(columns={
        "Invoice ID": "invoice_id",
        "Date": "sale_date",
        "Time": "sale_time",
        "Customer type": "customer_type",
        "Gender": "gender",
        "Product line": "product_line",
        "Unit price": "unit_price",
        "Quantity": "quantity",
        "Tax 5%": "tax",
        "Total": "total",
        "gross income": "gross_income",
        "Gross income": "gross_income",   # some variants use this case
        "cogs": "cogs",
        "COGS": "cogs",
        "Payment": "payment",
        "Rating": "rating",
    })
    df["sale_date"] = pd.to_datetime(df["sale_date"]).dt.date

    # Merge store and product keys
    df = df.merge(dim_store, on=["Branch", "City"], how="left")
    df = df.merge(dim_product, on="product_line", how="left")

    # Deterministic fact key
    df["sale_id"] = df["invoice_id"].astype(str) + ":" + df["product_key"].astype(str)

    fact_cols = [
        "sale_id", "invoice_id", "sale_date", "sale_time",
        "customer_type", "gender", "payment",
        "unit_price", "quantity", "cogs", "tax", "total", "gross_income",
        "rating", "store_key", "product_key"
    ]
    return df[fact_cols]