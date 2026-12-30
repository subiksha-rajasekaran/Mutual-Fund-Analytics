import pandas as pd
from pathlib import Path

ROOT = Path(r"C:\Users\rsubi\mutual_fund_analytics")
SCORECARD_PATH = ROOT / "fund_scorecard.csv"
FUND_MASTER_PATH = ROOT / "data" / "raw" / "01_fund_master.csv"


def recommend_funds(risk_appetite: str, top_n: int = 3):
    risk_clean = risk_appetite.strip().lower()

    scorecard = pd.read_csv(SCORECARD_PATH)
    master = pd.read_csv(FUND_MASTER_PATH)
    master.columns = [c.lower().strip() for c in master.columns]

    # Merge risk_grade from fund_master if available
    risk_cols = [c for c in master.columns if "risk" in c]
    if risk_cols and "amfi_code" in master.columns:
        risk_col = risk_cols[0]
        merged = scorecard.merge(master[["amfi_code", risk_col]], on="amfi_code", how="left")
        merged = merged.rename(columns={risk_col: "risk_grade"})
    else:
        # Fallback: bucket by annualized volatility if risk_grade column is missing
        merged = scorecard.copy()
        merged["risk_grade"] = pd.qcut(
            merged["annualized_vol_pct"],
            q=3,
            labels=["Low", "Moderate", "High"],
        )

    matched = merged[merged["risk_grade"].astype(str).str.lower().str.contains(risk_clean)]

    if matched.empty:
        print(f"No funds matched risk appetite '{risk_appetite}'. Showing top {top_n} overall.")
        matched = merged

    result = matched.sort_values("sharpe_ratio", ascending=False).head(top_n)
    cols = ["amfi_code", "risk_grade", "sharpe_ratio", "cagr_3y", "composite_score"]
    cols = [c for c in cols if c in result.columns]

    print(f"\nTop {top_n} Recommended Funds for '{risk_appetite.title()}' Risk Appetite:")
    print(result[cols].round(4).to_string(index=False))
    return result[cols]


if __name__ == "__main__":
    choice = input("Enter risk appetite (Low / Moderate / High): ")
    recommend_funds(choice)
    