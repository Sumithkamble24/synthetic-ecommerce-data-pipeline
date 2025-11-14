import sqlite3
import pandas as pd

# SQL query to join users, orders, order_items, and products tables
query = """
SELECT 
    u.user_id,
    u.name AS user_name,
    o.order_id,
    o.order_date,
    p.product_name,
    oi.quantity,
    oi.subtotal,
    o.total_amount AS total_order_amount
FROM users u
JOIN orders o ON u.user_id = o.user_id
JOIN order_items oi ON o.order_id = oi.order_id
JOIN products p ON oi.product_id = p.product_id
ORDER BY o.order_date ASC;
"""

# Connect to the database
conn = sqlite3.connect('ecom.db')

# Execute query and load results into a pandas DataFrame
df = pd.read_sql_query(query, conn)

# Close the connection
conn.close()

# Print the DataFrame
print("Query Results:")
print("=" * 100)
print(df)
print("=" * 100)
print(f"\nTotal rows: {len(df)}")

