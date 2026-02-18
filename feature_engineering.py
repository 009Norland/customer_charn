import pandas as pd
from sqlalchemy import create_engine
from dotenv import load_dotenv
import os

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///customer_churn.db")
engine = create_engine(DATABASE_URL)

# Load data
df = pd.read_sql("churn_data", engine)

# Feature engineering
df['avg_call_duration'] = df['total_call_minutes'] / df['total_calls']
df['payment_ratio'] = df['amount_paid'] / df['amount_due']

# Save back to database
df.to_sql("churn_features", engine, if_exists="replace", index=False)
print("Feature engineering complete: churn_features table updated.")
