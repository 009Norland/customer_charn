import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from sqlalchemy import create_engine
from dotenv import load_dotenv
import os

load_dotenv()
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///customer_churn.db")
engine = create_engine(DATABASE_URL)

df = pd.read_sql("churn_features", engine)

# Churn distribution
sns.countplot(x='churn', data=df)
plt.title("Customer Churn Distribution")
plt.show()

# Feature correlations
sns.heatmap(df.corr(), annot=True, cmap='coolwarm')
plt.title("Feature Correlations")
plt.show()
