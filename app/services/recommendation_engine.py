def generate_recommendations(
    forecast_result,
    demand_result,
    anomaly_result
):

    recommendations = []

    # -------------------------
    # Forecast Analysis
    # -------------------------

    avg_forecast = (
        sum(
            item["yhat"]
            for item in forecast_result
        )
        / len(forecast_result)
    )

    if avg_forecast > 50000:
        recommendations.append(
            "Increase inventory levels to prepare for expected demand growth."
        )
    else:
        recommendations.append(
            "Maintain current inventory levels and monitor sales closely."
        )

    # -------------------------
    # Demand Analysis
    # -------------------------

    mae = demand_result[
        "mean_absolute_error"
    ]

    if mae > 500:
        recommendations.append(
            "Demand predictions show high uncertainty. Review pricing and seasonal factors."
        )
    else:
        recommendations.append(
            "Demand forecasts are reliable enough for operational planning."
        )

    # -------------------------
    # Anomaly Analysis
    # -------------------------

    anomaly_count = anomaly_result[
        "total_anomalies"
    ]

    if anomaly_count > 1000:
        recommendations.append(
            "Investigate unusual transactions and potential operational issues."
        )
    elif anomaly_count > 500:
        recommendations.append(
            "Review abnormal sales patterns detected in the dataset."
        )
    else:
        recommendations.append(
            "Business operations appear stable with limited anomalies."
        )

    return recommendations