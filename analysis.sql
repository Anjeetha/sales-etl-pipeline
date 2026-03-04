import sqlite3
import pandas as pd

conn = sqlite3.connect("sales.db")

query = """
SELECT region,
       SUM(total_sales) AS total_revenue,
       COUNT(order_id) AS total_orders
FROM sales
GROUP BY region
ORDER BY total_revenue DESC;
"""

df = pd.read_sql_query(query, conn)

print(df)

conn.close()
