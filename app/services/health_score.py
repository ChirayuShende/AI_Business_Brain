def calculate_health_score(
    df,
    demand_result,
    anomaly_result
):

    total_score = 0

    # -------------------------
    # Revenue Score
    # -------------------------

    growth_rate = (
        df["sales_amount"]
        .pct_change()
        .mean() * 100
    )

    if growth_rate > 5:
        revenue_score = 40
    elif growth_rate > 2:
        revenue_score = 30
    elif growth_rate > 0:
        revenue_score = 20
    else:
        revenue_score = 10

    # -------------------------
    # Demand Score
    # -------------------------

    mae = demand_result[
        "mean_absolute_error"
    ]

    if mae < 100:
        demand_score = 30
    elif mae < 300:
        demand_score = 25
    elif mae < 500:
        demand_score = 20
    else:
        demand_score = 10

    # -------------------------
    # Anomaly Score
    # -------------------------

    anomaly_count = anomaly_result[
        "total_anomalies"
    ]

    if anomaly_count < 100:
        anomaly_score = 30
    elif anomaly_count < 500:
        anomaly_score = 25
    elif anomaly_count < 1000:
        anomaly_score = 20
    else:
        anomaly_score = 10

    total_score = (
        revenue_score
        + demand_score
        + anomaly_score
    )

    # -------------------------
    # Status
    # -------------------------

    if total_score >= 90:
        status = "Excellent"

    elif total_score >= 75:
        status = "Healthy"

    elif total_score >= 60:
        status = "Moderate"

    else:
        status = "Risky"

    return {
        "health_score": total_score,
        "status": status,
        "revenue_score": revenue_score,
        "demand_score": demand_score,
        "anomaly_score": anomaly_score
    }