from openpyxl import Workbook


def generate_excel_report(
    filepath,
    stats,
    forecast,
    anomalies,
    recommendations,
    health_score
):
    """
    Generate Business Intelligence Excel Report
    """

    wb = Workbook()

    # =====================================
    # Sheet 1: Summary
    # =====================================

    ws = wb.active
    ws.title = "Summary"

    ws.append(["Metric", "Value"])

    ws.append([
        "Total Revenue",
        stats["total_revenue"]
    ])

    ws.append([
        "Growth Rate (%)",
        stats["growth_rate"]
    ])

    ws.append([
        "Forecast Average",
        stats["forecast_average"]
    ])

    ws.append([
        "Anomaly Count",
        stats["anomaly_count"]
    ])

    ws.append([
        "Health Score",
        health_score["health_score"]
    ])

    ws.append([
        "Business Status",
        health_score["status"]
    ])

    # =====================================
    # Sheet 2: Forecast
    # =====================================

    forecast_sheet = wb.create_sheet(
        title="Forecast"
    )

    forecast_sheet.append([
        "Date",
        "Forecast",
        "Lower Bound",
        "Upper Bound"
    ])

    for item in forecast:

        forecast_sheet.append([
            str(item["ds"]),
            round(item["yhat"], 2),
            round(item["yhat_lower"], 2),
            round(item["yhat_upper"], 2)
        ])

    # =====================================
    # Sheet 3: Anomalies
    # =====================================

    anomaly_sheet = wb.create_sheet(
        title="Anomalies"
    )

    anomaly_sheet.append([
        "Date",
        "Sales Amount",
        "Quantity",
        "Discount (%)"
    ])

    for item in anomalies["anomalies"]:

        anomaly_sheet.append([
            str(item["transaction_date"]),
            item["sales_amount"],
            item["quantity"],
            item["discount_pct"]
        ])

    # =====================================
    # Sheet 4: Recommendations
    # =====================================

    recommendation_sheet = wb.create_sheet(
        title="Recommendations"
    )

    recommendation_sheet.append([
        "Recommendation"
    ])

    for recommendation in recommendations:

        recommendation_sheet.append([
            recommendation
        ])

    # =====================================
    # Save Workbook
    # =====================================

    wb.save(filepath)