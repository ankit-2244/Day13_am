# Part D: AI-Augmented Task

## 1. Exact Prompt Used:
"Write a Python function that takes a Pandas DataFrame and generates an automated data quality report including: shape, dtypes, missing values percentage, duplicate rows, unique value counts per column, and basic stats. Return the report as a dict and also print a formatted summary."

## 2. AI Output (ChatGPT):
```python
import pandas as pd

def generate_data_quality_report(df: pd.DataFrame):
    if df.empty:
        print("The DataFrame is empty.")
        return {}

    # Basic Info
    shape = df.shape
    dtypes = df.dtypes.to_dict()

    # Missing values percentage
    missing_percentage = (df.isnull().sum() / len(df)) * 100

    # Duplicate rows count
    duplicate_rows = df.duplicated().sum()

    # Unique value counts
    unique_counts = df.nunique()

    # Basic stats
    basic_stats = df.describe(include='all').to_dict()

    report_dict = {
        "shape": shape,
        "dtypes": dtypes,
        "missing_percentage": missing_percentage.to_dict(),
        "duplicate_rows": int(duplicate_rows),
        "unique_counts": unique_counts.to_dict(),
        "basic_stats": basic_stats
    }

    print("--- Data Quality Report ---")
    print(f"Shape: {shape[0]} rows, {shape[1]} columns")
    print(f"Duplicate Rows: {duplicate_rows}")
    print("\nMissing Values Percentage:")
    for col, pct in missing_percentage.items():
        if pct > 0:
            print(f"  {col}: {pct:.2f}%")
    
    print("\nUnique Values Count:")
    for col, count in unique_counts.items():
        print(f"  {col}: {count}")

    print("\nBasic Stats (Numeric):")
    print(df.describe())

    return report_dict
```

## 3. Testing the Output

**Test 1: Clean DataFrame**
```python
df_clean = pd.DataFrame({
    'id': [1, 2, 3],
    'name': ['Ali', 'Bea', 'Cat'],
    'score': [90, 85, 95]
})
generate_data_quality_report(df_clean)
```
*Result:* Worked perfectly. It accurately showed 0 missing values and provided proper summary stats.

**Test 2: Messy DataFrame**
```python
import numpy as np
df_messy = pd.DataFrame({
    'id': [1, 1, 3, np.nan],
    'name': ['Ali', 'Ali', None, 'Dan'],
    'status': ['Active', 'Active', 'Active', 'Active']
})
generate_data_quality_report(df_messy)
```
*Result:* Handled missing values properly and identified the duplicate row (first and second rows). However, using `.describe(include='all').to_dict()` created a slightly messy dictionary with a lot of NaN values applied to non-numeric columns.

## 4. Critical Evaluation

The AI wrote a good baseline implementation but has a few noticeable gaps. 

- **Edge Cases**: It partially handles empty DataFrames by checking `if df.empty` and returning early. However, if a dataset is full of NaNs or an all-null column is evaluated by `.describe()`, it can throw warnings or return useless results. 
- **Memory Usage**: The code completely missed the opportunity to include `df.memory_usage(deep=True).sum()`, which is a critical piece of information when dealing with large datasets inside Pandas. 
- **Useless Features**: It doesn't explicitly flag columns with a single unique value (like the `status` column in my messy test), even though it calculates the unique counts. Finding columns with 1 unique value is important because they don't add predictive value to ML models and can often be dropped.
- **Improvements I would make**: 
    1. Add memory usage calculation.
    2. Iterate through `unique_counts` and write a specific warning for the user when a column has exactly 1 unique value.
    3. Better formatting for the nested dictionaries inside the returned `basic_stats`, potentially splitting them into categorical and numerical dicts so it's easier to navigate programmatically.
