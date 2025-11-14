import sqlite3
import pandas as pd
import os
from pathlib import Path

# Database file name
DB_NAME = 'ecom.db'

# Remove existing database if it exists
if os.path.exists(DB_NAME):
    os.remove(DB_NAME)
    print(f"Removed existing {DB_NAME}")

# Create connection to SQLite database
conn = sqlite3.connect(DB_NAME)
cursor = conn.cursor()

print("Creating database tables...")

# Create users table
cursor.execute('''
    CREATE TABLE users (
        user_id INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        email TEXT NOT NULL,
        age INTEGER,
        city TEXT,
        signup_date DATE
    )
''')

# Create products table
cursor.execute('''
    CREATE TABLE products (
        product_id INTEGER PRIMARY KEY,
        product_name TEXT NOT NULL,
        category TEXT,
        price REAL
    )
''')

# Create orders table
cursor.execute('''
    CREATE TABLE orders (
        order_id INTEGER PRIMARY KEY,
        user_id INTEGER,
        order_date DATE,
        total_amount REAL,
        FOREIGN KEY (user_id) REFERENCES users(user_id)
    )
''')

# Create order_items table
cursor.execute('''
    CREATE TABLE order_items (
        item_id INTEGER PRIMARY KEY,
        order_id INTEGER,
        product_id INTEGER,
        quantity INTEGER,
        subtotal REAL,
        FOREIGN KEY (order_id) REFERENCES orders(order_id),
        FOREIGN KEY (product_id) REFERENCES products(product_id)
    )
''')

# Create payments table
cursor.execute('''
    CREATE TABLE payments (
        payment_id INTEGER PRIMARY KEY,
        order_id INTEGER,
        payment_method TEXT,
        payment_status TEXT,
        payment_date DATE,
        amount REAL,
        FOREIGN KEY (order_id) REFERENCES orders(order_id)
    )
''')

print("Tables created successfully!")

# Data folder path
data_folder = Path('data')

# Dictionary mapping CSV files to their corresponding tables
# Order matters: insert users and products first due to foreign key constraints
csv_to_table = {
    'users.csv': 'users',
    'products.csv': 'products',
    'orders.csv': 'orders',
    'order_items.csv': 'order_items',
    'payments.csv': 'payments'
}

print("\nLoading data from CSV files...")

# Read and insert data from each CSV file
for csv_file, table_name in csv_to_table.items():
    csv_path = data_folder / csv_file
    
    if not csv_path.exists():
        print(f"Warning: {csv_file} not found in data folder!")
        continue
    
    print(f"Reading {csv_file}...")
    
    # Read CSV file
    df = pd.read_csv(csv_path)
    
    # Insert data into table
    df.to_sql(table_name, conn, if_exists='append', index=False)
    
    print(f"  ✓ Inserted {len(df)} rows into {table_name}")

# Commit changes
conn.commit()

# Verify data was inserted
print("\nVerifying data insertion...")
for table_name in csv_to_table.values():
    cursor.execute(f"SELECT COUNT(*) FROM {table_name}")
    count = cursor.fetchone()[0]
    print(f"  {table_name}: {count} rows")

# Close connection
conn.close()

print(f"\n✓ Database '{DB_NAME}' created and populated successfully!")

