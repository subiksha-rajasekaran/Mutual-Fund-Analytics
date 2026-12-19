from pathlib import Path
import pandas as pd
import requests

output_folder=Path("C:/Users/rsubi/mutual_fund_analytics/data/raw")
output_folder.mkdir(parents=True, exist_ok=True)
schemas={
    125497: "hdfc_top_100_direct",
    119551: "sbi_bluechip",
    120503: "icici_bluechip",
    118632: "nippon_large_cap",
    119092: "axis_bluechip",
    120841: "kotak_bluechip",
}

def fetch_and_save_nav(schema_code,short_name):
    url=f"https://api.mfapi.in/mf/{schema_code}"
    print(f"Fetching data for {short_name} from {schema_code}...")
    response=requests.get(url,timeout=30)
    response.raise_for_status()
    payload=response.json()
    meta_info=payload.get("meta",{})
    nav_rows=payload.get("data",[])
    if not nav_rows:
        print(f"No NAV data found : {schema_code}")
        return
    nav_df=pd.DataFrame(nav_rows)
    nav_df["schema_code"]=schema_code
    nav_df["schema_code"]=meta_info.get("schema_code","")
    nav_df["fund_house"]=meta_info.get("fund_house","")
    nav_df["schema_category"]=meta_info.get("scheme_category","")

    output_path=output_folder/f"live_nav_{schema_code}_{short_name}.csv"
    nav_df.to_csv(output_path,index=False)
    print(f"Saved {len(nav_df)} rows to {output_path}")

for code,name in schemas.items():
    fetch_and_save_nav(code,name)