from pathlib import Path
import pandas as pd

raw_folder=Path("C:/Users/rsubi/mutual_fund_analytics/data/raw")
csv_files=list(raw_folder.glob("*.csv"))
csv_files.sort()
print(f"Found {len(csv_files)} CSV files in {raw_folder}")

for file_path in csv_files:
  print()
  print(f"FILE: {file_path.name}")
  print("-"*40)
  df=pd.read_csv(file_path)
  print("\n Shape(rows, columns):", df.shape)
  print("\n First 5 rows:\n", df.head())
  print("\n Missing values:\n", df.isnull().sum())


print("-"*40)
print("Exploring Fund Master")
print("-"*40)
fund_master_path=raw_folder/"01_fund_master.csv"
fund_master=pd.read_csv(fund_master_path)

print(list(fund_master.columns))
columns_to_check=["fund_house", "scheme_name", "category", "sub_category", "risk_category"]
for col in columns_to_check:
  if col in fund_master.columns:
    print(f"\nUnique values in '{col}':\n", fund_master[col].unique())
    for val in sorted(fund_master[col].unique()):
      print(f"  - {val}")
  else:
    print(f"\nColumn '{col}' not found in fund_master.csv")

print("-"*40)
print("AMFI CODE Validation")
print("-"*40)

nav_history_path=raw_folder/"02_nav_history.csv"
nav_history=pd.read_csv(nav_history_path)
master_code_col="amfi_code"
nav_code_col="nav"

master_codes=set(fund_master[master_code_col].dropna().unique())
nav_codes=set(nav_history[nav_code_col].dropna().unique())

missing_in_nav=master_codes - nav_codes
extra_in_nav=nav_codes - master_codes
print("Unique AMFI codes in fund_master.csv:", len(master_codes))
print("Unique AMFI codes in nav_history.csv:", len(nav_codes))
print("Codes in fund_master missing from nav_history:", len(missing_in_nav))

if missing_in_nav:
    print("Missing codes:", missing_in_nav)
print("Codes in nav_history not found in fund_master:", len(extra_in_nav))