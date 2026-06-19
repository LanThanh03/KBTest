import pandas as pd
import os
import glob

files = [f for f in glob.glob("*.xlsx") if not f.startswith("~$")]

for f in files:
    print(f"--- File: {f} ---")
    try:
        xl = pd.ExcelFile(f)
        for sheet_name in xl.sheet_names:
            print(f"\nSheet: {sheet_name}")
            df = xl.parse(sheet_name)
            if not df.empty:
                print(df.head(10).to_string(index=False))
            else:
                print("(Sheet is empty)")
    except Exception as e:
        print(f"Error reading {f}: {e}")
    print("\n" + "="*50 + "\n")
