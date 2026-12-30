from pathlib import Path
import pandas as pd
from sqlalchemy import create_engine,text

processed_folder=Path("C:/Users/rsubi/mutual_fund_analytics/data/processed")
db_path=Path("C:/Users/rsubi/mutual_fund_analytics/data/processed/bluestock_mf.db")
engine=create_engine(f"sqlite:///{db_path}")
csv_files=list(processed_folder.glob("*.csv"))
csv_files.sort()
print(f"Found {len(csv_files)} cleaned files to load.")
for file_path in csv_files:
  table_name=file_path.stem
  df=pd.read_csv(file_path)
  df.to_sql(
    name=table_name,
    con=engine,
    if_exists="replace",
    index=False,
  )
  csv_row_count=len(df)
  with engine.connect()as conn:
    result=conn.execute(text(f'SELECT COUNT(*) FROM "{table_name}"'))
    db_row_count=result.scalar()
  status="MATCH" if csv_row_count==db_row_count else "MISMATCH"
  print(f"Table: {table_name}, CSV rows: {csv_row_count}, DB rows: {db_row_count}, Status: {status}")
print(f"Database saved Successfully!")