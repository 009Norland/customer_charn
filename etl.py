import pandas as pd
import os
from sqlalchemy import create_engine
from dotenv import load_dotenv

load_dotenv()

# EXTRACT
customers = pd.read_csv("data/customers.csv")
usage = pd.read_csv("data/usage.csv")
billing = pd.read_csv("data/billing.csv")
churn = pd.read_csv("data/churn.csv")

# TRANSFORM
for df in [customers, usage, billing, churn]:
    df.columns = df.columns.str.strip().str.lower()

customers.drop_duplicates(inplace=True)
usage.fillna(0, inplace=True)
billing.fillna(0, inplace=True)
churn.drop_duplicates(inplace=True)

# MERGE
df = customers.merge(usage, on='customer_id', how='left')
df = df.merge(billing, on='customer_id', how='left')
df = df.merge(churn, on='customer_id', how='left')

# LOAD
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///customer_churn.db")
engine = create_engine(DATABASE_URL)
df.to_sql("churn_data", engine, if_exists="replace", index=False)

print("ETL complete: churn_data table loaded into database.")
