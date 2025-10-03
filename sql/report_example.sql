WITH monthly AS (
  SELECT
    f.store_key,
    st.Branch,
    st.City,
    p.product_line,
    DATE(strftime('%Y-%m-01', f.sale_date)) AS month_start,
    SUM(f.total)    AS monthly_sales,
    SUM(f.quantity) AS monthly_qty
  FROM fact_sales f
  JOIN dim_store   st ON f.store_key = st.store_key
  JOIN dim_product p  ON f.product_key = p.product_key
  GROUP BY 1,2,3,4,5
),
ranked AS (
  SELECT
    *,
    ROW_NUMBER() OVER (
      PARTITION BY store_key, month_start
      ORDER BY monthly_sales DESC
    ) AS product_rank,
    SUM(monthly_sales) OVER (
      PARTITION BY store_key
      ORDER BY month_start
      ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
    ) AS ytd_sales
  FROM monthly
)
SELECT
  Branch,
  City,
  strftime('%Y-%m', month_start) AS month,
  product_line,
  monthly_sales,
  monthly_qty,
  product_rank,
  ytd_sales
FROM ranked
WHERE product_rank <= 3
ORDER BY Branch, month_start, product_rank;