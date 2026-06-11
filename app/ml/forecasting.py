from prophet import Prophet
import pandas as pd


def forecast_sales(df):

    # -----------------------------
    # Prepare data for Prophet
    # Prophet requires:
    # ds -> date column
    # y  -> target column
    # -----------------------------
    
    forecast_df = (
        df.groupby('transaction_date')['sales_amount']
        .sum()
        .reset_index()
    )

    forecast_df.columns = ['ds', 'y']

    # -----------------------------
    # Create model
    # -----------------------------
    
    model = Prophet()

    # Train model
    model.fit(forecast_df)

    # -----------------------------
    # Future predictions
    # -----------------------------
    
    future = model.make_future_dataframe(periods=30)

    forecast = model.predict(future)

    # -----------------------------
    # Select important columns
    # -----------------------------
    
    result = forecast[['ds', 'yhat', 'yhat_lower', 'yhat_upper']]

    # Last 10 predictions
    result = result.tail(10)

    return result.to_dict(orient='records')