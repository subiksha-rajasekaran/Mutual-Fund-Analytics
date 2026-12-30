# Mutual Fund Analytics — Data Dictionary

**Database:** `bluestock_mf.db` (SQLite)  
**Processed Data Folder:** `data/processed/`  

---

## 1. `dim_fund` (Source: `fund_master.csv`)
| Column | Data Type | Key | Business Definition |
|---|---|---|---|
| `amfi_code` | INTEGER | PK | Unique 6-digit AMFI scheme code identifying a specific mutual fund plan/option. |
| `scheme_name` | TEXT | — | Official registered name of the mutual fund scheme. |
| `fund_house` | TEXT | — | Asset Management Company (AMC) managing the fund (e.g., HDFC, SBI). |
| `category` | TEXT | — | Broad asset class category (e.g., Equity, Debt, Hybrid). |
| `sub_category` | TEXT | — | Specific SEBI sub-category (e.g., Large Cap, Mid Cap, ELSS). |
| `risk_grade` | TEXT | — | Riskometer classification (e.g., Low, Moderate, Very High). |
| `plan_type` | TEXT | — | Direct or Regular plan. |
| `option_type` | TEXT | — | Growth or IDCW (dividend) option. |

---

## 2. `dim_date` (Generated Calendar Dimension)
| Column | Data Type | Key | Business Definition |
|---|---|---|---|
| `date_key` | INTEGER | PK | Surrogate date key in `YYYYMMDD` format. |
| `full_date` | DATE | — | Calendar date (`YYYY-MM-DD`). |
| `year` | INTEGER | — | Calendar year (e.g., `2026`). |
| `quarter` | INTEGER | — | Calendar quarter (`1`–`4`). |
| `month` | INTEGER | — | Month number (`1`–`12`). |
| `month_name` | TEXT | — | Full month name (e.g., `December`). |
| `day` | INTEGER | — | Day of the month (`1`–`31`). |
| `day_of_week` | TEXT | — | Day name (e.g., `Monday`). |
| `is_weekend` | INTEGER | — | Flag indicating weekend (`1` = Sat/Sun, `0` = Weekday). |

---

## 3. `fact_nav` (Source: `nav_history.csv` + live API `mfapi.in`)
| Column | Data Type | Key | Business Definition |
|---|---|---|---|
| `nav_id` | INTEGER | PK | Auto-incrementing unique record ID. |
| `amfi_code` | INTEGER | FK | References `dim_fund(amfi_code)`. |
| `date_key` | INTEGER | FK | References `dim_date(date_key)`. |
| `nav_date` | DATE | — | Valuation date of the Net Asset Value. |
| `nav` | REAL | — | Per-unit market price of the mutual fund scheme (validated `> 0`; holidays forward-filled). |

---

## 4. `fact_transactions` (Source: `investor_transactions.csv`)
| Column | Data Type | Key | Business Definition |
|---|---|---|---|
| `transaction_id` | TEXT | PK | Unique identifier for each investor transaction. |
| `amfi_code` | INTEGER | FK | References `dim_fund(amfi_code)`. |
| `date_key` | INTEGER | FK | References `dim_date(date_key)`. |
| `transaction_date` | DATE | — | Date the transaction was executed. |
| `investor_id` | TEXT | — | Unique identifier for the investor. |
| `state` | TEXT | — | Indian state of the investor. |
| `transaction_type` | TEXT | — | Standardized type: `SIP`, `Lumpsum`, or `Redemption`. |
| `amount` | REAL | — | Transaction value in INR (validated `> 0`). |
| `kyc_status` | TEXT | — | Investor KYC verification status. |

---

## 5. `fact_performance` (Source: `scheme_performance.csv`)
| Column | Data Type | Key | Business Definition |
|---|---|---|---|
| `perf_id` | INTEGER | PK | Auto-incrementing unique record ID. |
| `amfi_code` | INTEGER | FK | References `dim_fund(amfi_code)`. |
| `return_1y` | REAL | — | 1-year annualized return (%). |
| `return_3y` | REAL | — | 3-year annualized return (%). |
| `return_5y` | REAL | — | 5-year annualized return (%). |
| `expense_ratio` | REAL | — | Total Expense Ratio (%), checked against normal range `0.1%`–`2.5%`. |
| `expense_ratio_flag` | INTEGER | — | `1`/`True` if `expense_ratio` is outside `0.1%`–`2.5%`. |
| `return_anomaly_flag` | INTEGER | — | `1`/`True` if any return is `< -90%` or `> 300%`. |

---

## 6. `fact_aum` (Source: `aum_data.csv`)
| Column | Data Type | Key | Business Definition |
|---|---|---|---|
| `aum_id` | INTEGER | PK | Auto-incrementing unique record ID. |
| `amfi_code` | INTEGER | FK | References `dim_fund(amfi_code)`. |
| `date_key` | INTEGER | FK | References `dim_date(date_key)`. |
| `report_date` | DATE | — | Reporting date for AUM snapshot. |
| `aum_crore` | REAL | — | Assets Under Management in INR Crores. |