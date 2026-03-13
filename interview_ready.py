import pandas as pd

"""
=========================================
Part C: Interview Ready
=========================================

Q1 (Conceptual): Explain the difference between .loc[] and .iloc[] with examples. 
What happens with df.loc[0:3] vs df.iloc[0:3] when the index is 0,1,2,3,4? 
What if the index is 'a','b','c','d','e'?

Answer:
.loc[] is label-based indexing. It selects rows and columns based on their labels (the actual names of the index or columns).
.iloc[] is position-based indexing (integer location). It selects rows and columns based on their integer position, starting from 0, much like standard Python lists.

Example with index 0,1,2,3,4:
- df.loc[0:3] looks for the *labels* 0, 1, 2, and 3. Importantly, .loc slices are INCLUSIVE. This means it includes both the start boundary and the end boundary. So it returns rows with labels 0, 1, 2, and 3 (total of 4 rows).
- df.iloc[0:3] looks for integer *positions* 0, 1, and 2. Just like Python lists, .iloc slices are EXCLUSIVE of the end boundary. It returns the 1st, 2nd, and 3rd rows (total of 3 rows).

Example with index 'a', 'b', 'c', 'd', 'e':
- df.loc[0:3] will immediately throw a KeyError (or TypeError) because the labels 0 and 3 do not exist in the index anymore. The correct code would be df.loc['a':'d'].
- df.iloc[0:3] works exactly the same as in the first example, returning the first 3 rows regardless of what the index labels are, because it simply ignores the labels.

"""

# Q2 (Coding):
def analyze_csv(filepath):
    """
    Loads a CSV, prints the 'First 5 Minutes' checklist, and returns a dict with basic dataset stats.
    """
    try:
        df = pd.read_csv(filepath)
    except FileNotFoundError:
        print(f"Error: Could not find file at {filepath}")
        return {}
        
    print(f"--- First 5 Minutes for {filepath} ---")
    print("\n1. Head:")
    print(df.head())
    print("\n2. Info:")
    df.info() # info prints directly
    print("\n3. Describe:")
    print(df.describe(include='all'))
    print("\n4. Shape:")
    print(df.shape)
    
    numeric_cols = df.select_dtypes(include=['number']).columns.tolist()
    categorical_cols = df.select_dtypes(exclude=['number']).columns.tolist()
    null_counts = df.isnull().sum().to_dict()
    memory_mb = df.memory_usage(deep=True).sum() / (1024 * 1024)
    
    return {
        "num_rows": df.shape[0],
        "num_cols": df.shape[1],
        "numeric_cols": numeric_cols,
        "categorical_cols": categorical_cols,
        "null_counts": null_counts,
        "memory_mb": round(memory_mb, 2)
    }

# Q3 (Debug): 
# Fixed code below:
def debug_challenge():
    df = pd.DataFrame({
        "name": ["Alice", "Bob", "Charlie"],
        "age": [25, 30, 35],
        "salary": [50000, 60000, 70000]
    })
     
    # Bug 1 Fix: Used bitwise & and added parentheses around each statement for pandas series boolean conditions
    high_earners = df[(df["age"] > 25) & (df["salary"] > 55000)]
     
    # Bug 2 Fix: Used .loc to update a single cell properly instead of chained indexing
    df.loc[0, "age"] = 26
     
    # Bug 3 Fix: iloc is exclusive, so to get 3 rows (0, 1, 2) it must be 0:3 instead of 0:2
    first_two = df.iloc[0:3] 
    print(f"Got {len(first_two)} rows, expected 3")

if __name__ == "__main__":
    debug_challenge()
    
    # Just a small test for the analyze_csv function (needs a valid file to work completely)
    # print("\nTesting analyze_csv():")
    # stats = analyze_csv("test.csv")
    # print(stats)
