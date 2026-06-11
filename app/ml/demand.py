from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import mean_absolute_error

import pandas as pd


def demand_prediction(df):

    # -----------------------------
    # Create copy
    # -----------------------------
    
    df = df.copy()

    # -----------------------------
    # Encode categorical columns
    # -----------------------------
    
    label_encoder = LabelEncoder()

    df['product_category'] = label_encoder.fit_transform(
        df['product_category']
    )

    df['region'] = label_encoder.fit_transform(
        df['region']
    )

    # -----------------------------
    # Features & Target
    # -----------------------------
    
    X = df[[
        'unit_price',
        'discount_pct',
        'product_category',
        'region',
        'month',
        'day'
    ]]

    y = df['quantity']

    # -----------------------------
    # Split dataset
    # -----------------------------
    
    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42
    )

    # -----------------------------
    # Train model
    # -----------------------------
    
    model = RandomForestRegressor(
        n_estimators=100,
        random_state=42
    )

    model.fit(X_train, y_train)

    # -----------------------------
    # Predictions
    # -----------------------------
    
    predictions = model.predict(X_test)

    # -----------------------------
    # Accuracy
    # -----------------------------
    
    mae = mean_absolute_error(y_test, predictions)

    # -----------------------------
    # Sample results
    # -----------------------------
    
    sample_predictions = predictions[:10]

    return {
        "mean_absolute_error": round(mae, 2),
        "sample_predictions": sample_predictions.tolist()
    }