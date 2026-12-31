# Bluestock Mutual Fund Analytics Capstone

An end-to-end mutual fund data analytics capstone covering automated ETL pipelines, SQLite database modeling, exploratory data analysis, quantitative risk/return metrics, an interactive 4-page Power BI dashboard, a CLI fund recommender, and executive reporting.

- **Author:** Subiksha Rajasekaran (Data Analyst Intern, Bluestock Fintech)
- **Timeline:** 2022–2026 (40 schemes, 46,000 cleaned daily NAV rows)
- **Tech Stack:** Python (`pandas`, `numpy`, `scipy`, `sqlalchemy`, `requests`, `matplotlib`, `seaborn`, `plotly`), SQLite, Power BI Desktop

---

## Key Headline Findings

- **Industry AUM Growth:** Scaled from ₹39.0 Lakh Cr (2022) to **₹81.0 Lakh Cr (2025)**, led by SBI Mutual Fund (~₹12.5 Lakh Cr).
- **Record SIP Momentum:** Monthly SIP inflows hit an all-time high of **₹31,002 Cr in December 2025**.
- **Rapid Retail Adoption:** Industry folios nearly doubled from **13.26 Cr (Jan 2022)** to **26.12 Cr (Dec 2025)**.
- **Risk-Adjusted Analytics:** Computed 252-day annualized CAGR, Sharpe, Sortino, OLS Alpha/Beta, Max Drawdown, Historical VaR (95%) & CVaR, Sector HHI, and a 0–100 Composite Fund Scorecard.
- **Retention Intelligence:** Cohort analysis and SIP continuity tracking flag investors with 6+ transactions and average gaps `> 35 days` as `at-risk`.

---

## Project Structure

```text
mutual_fund_analytics/
├── data/
│   ├── raw/                     # 10 core CSV datasets + 6 live mfapi.in CSV snapshots
│   └── processed/               # Cleaned, validated CSV exports
├── notebooks/
│   ├── EDA_Analysis.ipynb       # Task 1–10 EDA & 15+ visualizations
│   ├── Performance_Analytics.ipynb  # CAGR, Sharpe, Sortino, Alpha/Beta, Scorecard
│   └── Advanced_Analytics.ipynb # VaR/CVaR, Rolling Sharpe, Cohorts, SIP Continuity, HHI
├── dashboard/
│   └── bluestock_mf_dashboard.pbix  # 4-page interactive Power BI dashboard
├── reports/
│   ├── Final_Report.pdf         # Complete capstone report
│   ├── Bluestock_MF_Presentation.pptx  # 12-slide executive presentation
│   ├── Dashboard.pdf            # Exported Power BI PDF
│   ├── benchmark_comparison_top5.png
│   ├── rolling_sharpe_chart.png
│   └── eda_charts/              # Exported EDA PNG & HTML visuals
├── run_pipeline.py              # Master script to run ingestion & live NAV fetch
├── recommender.py               # CLI risk-based mutual fund recommender
├── fund_scorecard.csv           # Weighted 0–100 composite fund rankings
├── alpha_beta.csv               # OLS Alpha, Beta, R², and p-values
├── var_cvar_report.csv          # Historical VaR (95%) & CVaR for all 40 schemes
├── requirements.txt
└── README.md
