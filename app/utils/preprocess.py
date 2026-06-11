import pandas as pd
import numpy as np


def preprocess_data(df):

    # Create copy
    df = df.copy()

    # -----------------------------
    # Convert date column
    # -----------------------------
    df['transaction_date'] = pd.to_datetime(
        df['transaction_date'],
        errors='coerce'
    )

    # Remove invalid dates
    df = df.dropna(subset=['transaction_date'])

    # -----------------------------
    # Handle missing values
    # -----------------------------
    df = df.ffill()

    # -----------------------------
    # Remove duplicate rows
    # -----------------------------
    df.drop_duplicates(inplace=True)

    # -----------------------------
    # Create synthetic expense column
    # -----------------------------
    np.random.seed(42)

    df['expense'] = (
        df['sales_amount']
        * np.random.uniform(0.2, 0.5, len(df))
    )

    # -----------------------------
    # Create additional useful features
    # -----------------------------
    df['year'] = df['transaction_date'].dt.year
    df['month'] = df['transaction_date'].dt.month
    df['day'] = df['transaction_date'].dt.day

    return df