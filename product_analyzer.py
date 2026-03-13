import pandas as pd
import numpy as np
import os

def run_analysis():
    # 1. Create a DataFrame with 20+ products
    data = [
        {"name": "Laptop Pro", "category": "Electronics", "price": 1200.0, "stock": 45, "rating": 4.5, "num_reviews": 320},
        {"name": "Wireless Mouse", "category": "Electronics", "price": 25.0, "stock": 150, "rating": 4.2, "num_reviews": 850},
        {"name": "Mechanical Keyboard", "category": "Electronics", "price": 85.0, "stock": 60, "rating": 4.8, "num_reviews": 410},
        {"name": "Noise Cancelling Headphones", "category": "Electronics", "price": 250.0, "stock": 30, "rating": 4.6, "num_reviews": 560},
        {"name": "4K Monitor", "category": "Electronics", "price": 300.0, "stock": 25, "rating": 4.4, "num_reviews": 120},
        {"name": "Smartphone", "category": "Electronics", "price": 999.0, "stock": 100, "rating": 4.7, "num_reviews": 1200},
        {"name": "Cotton T-Shirt", "category": "Clothing", "price": 15.0, "stock": 200, "rating": 4.0, "num_reviews": 45},
        {"name": "Jeans", "category": "Clothing", "price": 45.0, "stock": 110, "rating": 4.1, "num_reviews": 89},
        {"name": "Winter Coat", "category": "Clothing", "price": 120.0, "stock": 40, "rating": 4.7, "num_reviews": 210},
        {"name": "Running Shoes", "category": "Clothing", "price": 80.0, "stock": 85, "rating": 4.3, "num_reviews": 340},
        {"name": "Socks Pack", "category": "Clothing", "price": 10.0, "stock": 300, "rating": 4.5, "num_reviews": 150},
        {"name": "Python Crash Course", "category": "Books", "price": 30.0, "stock": 120, "rating": 4.9, "num_reviews": 1500},
        {"name": "Data Science Handbook", "category": "Books", "price": 40.0, "stock": 80, "rating": 4.7, "num_reviews": 890},
        {"name": "Atomic Habits", "category": "Books", "price": 18.0, "stock": 250, "rating": 4.8, "num_reviews": 5000},
        {"name": "The Alchemist", "category": "Books", "price": 15.0, "stock": 180, "rating": 4.6, "num_reviews": 8000},
        {"name": "Clean Code", "category": "Books", "price": 45.0, "stock": 50, "rating": 4.8, "num_reviews": 2500},
        {"name": "Coffee Maker", "category": "Home", "price": 60.0, "stock": 70, "rating": 4.2, "num_reviews": 430},
        {"name": "Blender", "category": "Home", "price": 35.0, "stock": 90, "rating": 4.0, "num_reviews": 310},
        {"name": "Vacuum Cleaner", "category": "Home", "price": 150.0, "stock": 45, "rating": 4.5, "num_reviews": 670},
        {"name": "Bed Sheets", "category": "Home", "price": 40.0, "stock": 150, "rating": 4.3, "num_reviews": 220},
        {"name": "Desk Lamp", "category": "Home", "price": 20.0, "stock": 100, "rating": 4.1, "num_reviews": 180},
        {"name": "Smart TV", "category": "Electronics", "price": 800.0, "stock": 20, "rating": 4.6, "num_reviews": 920}
    ]
    df = pd.DataFrame(data)

    # 2. 'First 5 Minutes' checklist
    print("--- First 5 Minutes Checklist ---")
    print("\n1. Head (First 5 rows):")
    print(df.head())
    print("\n2. Info:")
    df.info() # df.info() prints directly to console
    print("\n3. Describe (Summary statistics):")
    print(df.describe())
    print("\n4. Shape (Rows, Columns):")
    print(df.shape)

    # 3. Uses .loc[] 
    print("\n================== .loc[] Operations ==================\n")
    
    # (a) select all Electronics
    electronics = df.loc[df['category'] == 'Electronics']
    print("All Electronics:")
    print(electronics)

    # (b) select products rated > 4.0 with price < 5000
    highly_rated_affordable = df.loc[(df['rating'] > 4.0) & (df['price'] < 5000)]
    print("\nProducts rated > 4.0 with price < 5000:")
    print(highly_rated_affordable)

    # (c) update stock for a specific product
    print("\nUpdating stock for 'Laptop Pro'...")
    df.loc[df['name'] == 'Laptop Pro', 'stock'] = 60
    print(df.loc[df['name'] == 'Laptop Pro'])

    # 4. Uses .iloc[]
    print("\n================== .iloc[] Operations ==================\n")
    
    # (a) get first 5 and last 5 products
    first_5 = df.iloc[:5]
    last_5 = df.iloc[-5:]
    print("First 5 products:")
    print(first_5)
    print("\nLast 5 products:")
    print(last_5)

    # (b) select every other row
    every_other = df.iloc[::2]
    print("\nEvery other row:")
    print(every_other)

    # (c) get rows 10-15 with columns 0-3
    rows_10_15_cols_0_3 = df.iloc[10:16, 0:4] # 10 to 15 is 6 rows, col 0,1,2,3 is index 0:4
    print("\nRows 10-15 with Columns 0-3:")
    print(rows_10_15_cols_0_3)

    # 5. Creates 3 new filtered DataFrames
    budget_products = df.loc[df['price'] < 1000]
    premium_products = df.loc[df['price'] > 10000]
    popular_products = df.loc[(df['num_reviews'] > 100) & (df['rating'] > 4.0)]

    # 6. Exports each filtered DataFrame to a separate CSV file using a loop
    dataframes_to_export = {
        "budget_products.csv": budget_products,
        "premium_products.csv": premium_products,
        "popular_products.csv": popular_products
    }

    # Store in a subfolder just to be organized
    export_dir = "csv_exports"
    os.makedirs(export_dir, exist_ok=True)

    print("\n================== Exporting Data ==================")
    for filename, dataframe in dataframes_to_export.items():
        filepath = os.path.join(export_dir, filename)
        dataframe.to_csv(filepath, index=False)
        print(f"Exported {filename} successfully ({len(dataframe)} rows).")

if __name__ == "__main__":
    run_analysis()
