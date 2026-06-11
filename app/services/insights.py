def generate_business_insights(
    forecast_result,
    demand_result,
    anomaly_result
):

    insights = []

    # -----------------------------
    # Forecast Insight
    # -----------------------------
    
    latest_forecast = forecast_result[-1]['yhat']

    if latest_forecast > 50000:
        insights.append(
            "Sales are expected to increase significantly in upcoming days."
        )
        insights.append(
            "Consider increasing inventory stock levels."
        )
    else:
        insights.append(
            "Sales growth appears stable."
        )

    # -----------------------------
    # Demand Insight
    # -----------------------------
    
    avg_demand = (
        sum(demand_result['sample_predictions'])
        / len(demand_result['sample_predictions'])
    )

    if avg_demand > 15:
        insights.append(
            "Product demand is high. Maintain adequate stock."
        )
    else:
        insights.append(
            "Demand is moderate. Avoid overstocking."
        )

    # -----------------------------
    # Anomaly Insight
    # -----------------------------
    
    total_anomalies = anomaly_result['total_anomalies']

    if total_anomalies > 100:
        insights.append(
            "Unusual business transactions detected."
        )
        insights.append(
            "Review high-value transactions and discounts."
        )
    else:
        insights.append(
            "No major anomalies detected."
        )

    return insights