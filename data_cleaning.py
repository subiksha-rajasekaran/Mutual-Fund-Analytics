from pathlib import Path
import pandas as pd
raw_folder=Path("C:/Users/rsubi/mutual_fund_analytics/data/raw")
processed_folder=Path("C:/Users/rsubi/mutual_fund_analytics/data/processed")
processed_folder.mkdir(parents=True, exist_ok=True)

print("-"*60)
print("Cleaning nav_history.csv")
print("-"*60)

nav_path=raw_folder/"02_nav_history.csv"
nav_df=pd.read_csv(nav_path)

print("Original shape:", nav_df.shape)
code_col="amfi_code"
date_col="date"
nav_col="nav"

nav_df[date_col]=pd.to_datetime(nav_df[date_col], errors='coerce')
nav_df[nav_col]=pd.to_numeric(nav_df[nav_col], errors='coerce')
nav_df=nav_df.dropna(subset=[code_col, date_col])
nav_df=nav_df.sort_values(by=[code_col, date_col])

before_dedup=len(nav_df)
nav_df=nav_df.drop_duplicates(subset=[code_col, date_col], keep='last')
removed_dups=before_dedup - len(nav_df)
print("Duplicates removed:", removed_dups)

missing_before=nav_df[nav_col].isnull().sum()
nav_df[nav_col]=nav_df[nav_col].fillna(method='ffill')
missing_after=nav_df[nav_col].isnull().sum()
print("Missing NAV before ffill:", missing_before)
print("Missing NAV after ffill:", missing_after)

invalid_nav_count=(nav_df[nav_col] <= 0).sum()
print("Rows with NAV<=0 removed:", invalid_nav_count)
nav_df=nav_df[nav_df[nav_col] > 0]

output_path=processed_folder/"02_nav_history_cleaned.csv"
nav_df.to_csv(output_path, index=False)
print("Cleaned shape:", nav_df.shape)
print("SAVED to :", output_path)

print("-"*60)
print("Cleaning investor_transactions.csv")
print("-"*60)

trans_path=raw_folder/"08_investor_transactions.csv"
trans_df=pd.read_csv(trans_path)

print("Original shape:", trans_df.shape)
trans_date_col="transaction_date"
trans_type_col="transaction_type"
amount_col="amount_inr"
kyc_col="kyc_status"

trans_df[trans_type_col]=trans_df[trans_type_col].str.lower()
type_mapping={
  "sip": "SIP",
  "systematic investment plan": "SIP",
  "lumpsum": "Lumpsum",
  "lump sum": "Lumpsum",
  "lump_sum": "Lumpsum",
  "redemption": "Redemption",
  "redeem": "Redemption",
  "switch": "Switch",
  "sell": "Redemption",

}
trans_df[trans_type_col]=trans_df[trans_type_col].replace(type_mapping)
print("Unique Transaction values:", trans_df[trans_type_col].value_counts(dropna=False))
trans_df[trans_date_col]=pd.to_numeric(trans_df[trans_date_col], errors='coerce')
invalid_amount_count = (trans_df[amount_col] <= 0).sum()
missing_amount_count = trans_df[amount_col].isnull().sum()
print(f"Missing amounts removed: {missing_amount_count}")
print(f"Amounts <= 0 removed: {invalid_amount_count}")

trans_df = trans_df.dropna(subset=[amount_col])
trans_df = trans_df[trans_df[amount_col] > 0]

trans_df[trans_date_col] = pd.to_datetime(trans_df[trans_date_col], errors="coerce")

invalid_date_count = trans_df[trans_date_col].isnull().sum()
print(f"Invalid dates removed: {invalid_date_count}")
trans_df = trans_df.dropna(subset=[trans_date_col])

# 4. Check KYC status enum values
if kyc_col in trans_df.columns:
    trans_df[kyc_col] = trans_df[kyc_col].astype(str).str.strip().str.title()
    print("\nUnique KYC status values:")
    print(trans_df[kyc_col].value_counts(dropna=False))
else:
    print(f"\nColumn '{kyc_col}' not found. Available columns: {list(trans_df.columns)}")

before_dedup = len(trans_df)
trans_df = trans_df.drop_duplicates()
print(f"Exact duplicate rows removed: {before_dedup - len(trans_df)}")

# 6. Save cleaned file to data/processed/
trans_output_path = processed_folder / "08_investor_transactions_cleaned.csv"
trans_df.to_csv(trans_output_path, index=False)

print(f"Cleaned shape: {trans_df.shape}")
print(f"Saved to: {trans_output_path}")

print("\n" + "=" * 60)
print("CLEANING scheme_performance.csv")
print("=" * 60)

perf_path = raw_folder / "07_scheme_performance.csv"
perf_df = pd.read_csv(perf_path)

print(f"Original shape: {perf_df.shape}")
print(f"Columns: {list(perf_df.columns)}")

# 1. Identify return columns automatically (adjust if your column names differ)
return_cols = [col for col in perf_df.columns if "return" in col.lower()]
print(f"Detected return columns: {return_cols}")

for col in return_cols:
    perf_df[col] = perf_df[col].astype(str).str.replace("%", "", regex=False)
    perf_df[col] = perf_df[col].str.strip()
    perf_df[col] = pd.to_numeric(perf_df[col], errors="coerce")

# 2. Validate expense_ratio range (0.1% to 2.5%)
expense_col = "expense_ratio"
if expense_col in perf_df.columns:
    perf_df[expense_col] = perf_df[expense_col].astype(str).str.replace("%", "", regex=False)
    perf_df[expense_col] = perf_df[expense_col].str.strip()
    perf_df[expense_col] = pd.to_numeric(perf_df[expense_col], errors="coerce")

    out_of_range_mask = (perf_df[expense_col] < 0.1) | (perf_df[expense_col] > 2.5)
    perf_df["expense_ratio_flag"] = out_of_range_mask
    print(f"Expense ratio out of range (0.1% - 2.5%): {out_of_range_mask.sum()} rows")
else:
    print(f"Column '{expense_col}' not found. Check column list above.")

# 3. Flag extreme return anomalies (< -90% or > 300%)
perf_df["return_anomaly_flag"] = False
for col in return_cols:
    col_anomaly = (perf_df[col] < -90) | (perf_df[col] > 300)
    anomaly_count = col_anomaly.sum()
    print(f"Anomalies in {col} (< -90% or > 300%): {anomaly_count} rows")
    perf_df["return_anomaly_flag"] = perf_df["return_anomaly_flag"] | col_anomaly

# 4. Save cleaned file to data/processed/
perf_output_path = processed_folder / "07_scheme_performance_cleaned.csv"
perf_df.to_csv(perf_output_path, index=False)

print(f"Cleaned shape: {perf_df.shape}")
print(f"Saved to: {perf_output_path}")