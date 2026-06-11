from sklearn.ensemble import IsolationForest


def detect_anomalies(df):

    # -----------------------------
    # Create copy
    # -----------------------------
    
    df = df.copy()

    # -----------------------------
    # Features for anomaly detection
    # -----------------------------
    
    features = df[[
        'sales_amount',
        'quantity',
        'discount_pct',
        'expense'
    ]]

    # -----------------------------
    # Create model
    # -----------------------------
    
    model = IsolationForest(
        contamination=0.02,
        random_state=42
    )

    # -----------------------------
    # Train & predict
    # -----------------------------
    
    df['anomaly'] = model.fit_predict(features)

    # -----------------------------
    # Extract anomalies
    # -----------------------------
    
    anomalies = df[df['anomaly'] == -1]

    # -----------------------------
    # Return important columns
    # -----------------------------
    
    result = anomalies[[
        'transaction_date',
        'sales_amount',
        'quantity',
        'discount_pct'
    ]]
    print("TOTAL ROWS =", len(df))
    
    return {
        "total_anomalies": len(result),
        "anomalies": result.head(10).to_dict(orient='records')
    }