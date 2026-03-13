import pandas as pd

def generate_report():
    # 1. Creates 3 separate DataFrames representing sales data from 3 different months
    january_data = {
        "order_id": [101, 102, 103, 104, 105],
        "product": ["Laptop", "Mouse", "Keyboard", "Laptop", "Monitor"],
        "revenue": [1200, 25, 85, 1200, 300],
        "quantity": [1, 1, 1, 1, 1]
    }
    january_sales = pd.DataFrame(january_data)
    
    february_data = {
        "order_id": [201, 202, 203, 204],
        "product": ["Mouse", "Monitor", "Monitor", "Keyboard"],
        "revenue": [25, 300, 300, 85],
        "quantity": [1, 1, 1, 1]
    }
    february_sales = pd.DataFrame(february_data)
    
    march_data = {
        "order_id": [301, 302, 303, 304, 305, 306],
        "product": ["Laptop", "Laptop", "Mouse", "Keyboard", "Monitor", "Headphones"],
        "revenue": [1200, 1200, 25, 85, 300, 150],
        "quantity": [1, 1, 1, 1, 1, 1]
    }
    march_sales = pd.DataFrame(march_data)

    months_data = {
        "January": january_sales,
        "February": february_sales,
        "March": march_sales
    }

    summary_stats = {}

    # 2. For each month, calculates: total revenue, average order value, top-selling product
    for month, df in months_data.items():
        total_revenue = df["revenue"].sum()
        avg_order_value = df["revenue"].mean()
        
        # Calculate top selling product by count
        top_product = df["product"].value_counts().idxmax()
        
        summary_stats[month] = {
            "Total Revenue": total_revenue,
            "Average Order Value": round(avg_order_value, 2),
            "Top Selling Product": top_product
        }

    # 3. Creates a summary comparison DataFrame with months as index and metrics as columns
    # Transposing out dictionary gives us the months as index
    summary_df = pd.DataFrame(summary_stats).T
    print("\n--- Summary Comparison Report ---")
    print(summary_df)
    
    # Let's combine all months into a single dataframe using pd.concat() for Question 4 and 5
    january_sales['month'] = 'January'
    february_sales['month'] = 'February'
    march_sales['month'] = 'March'
    
    all_sales = pd.concat([january_sales, february_sales, march_sales], ignore_index=True)

    # 4. Uses .query() method for filtering
    print("\n--- Filtering with .query() ---")
    # Query for all sales for Laptops that were $1000 or more
    premium_laptop_sales = all_sales.query("product == 'Laptop' and revenue >= 1000")
    print("High value laptop sales:")
    print(premium_laptop_sales)

    # 5. Uses .nlargest() and .nsmallest() to find outliers
    print("\n--- Finding Outliers ---")
    
    # Largest sales by revenue
    top_3_sales = all_sales.nlargest(3, 'revenue')
    print("Top 3 Largest Sales (Outliers on the high end):")
    print(top_3_sales[['order_id', 'product', 'revenue', 'month']])
    
    # Smallest sales by revenue
    bottom_3_sales = all_sales.nsmallest(3, 'revenue')
    print("\nBottom 3 Smallest Sales (Outliers on the low end):")
    print(bottom_3_sales[['order_id', 'product', 'revenue', 'month']])

if __name__ == "__main__":
    generate_report()
