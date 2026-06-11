from fastapi import APIRouter
from fastapi import Depends

from sqlalchemy.orm import Session

from app.database import get_db

from app.auth.auth_bearer import get_current_user

from app.services.data_service import get_user_dataframe

from app.ml.forecasting import forecast_sales

from app.ml.anomaly_detection import detect_anomalies


router = APIRouter()


@router.get("/dashboard-stats")
def dashboard_stats(
    db: Session = Depends(get_db),
    current_user: str = Depends(get_current_user)
):

    df = get_user_dataframe(
        db,
        current_user
    )

    if df.empty:
        return {
            "error": "No data found"
        }

    # -----------------------------------
    # Revenue
    # -----------------------------------

    total_revenue = float(
        df["sales_amount"].sum()
    )

    # -----------------------------------
    # Growth %
    # -----------------------------------

    monthly_sales = (
        df.groupby(
            df["transaction_date"].dt.to_period("M")
        )["sales_amount"]
        .sum()
    )

    growth_rate = round(
        monthly_sales.pct_change().mean() * 100,
        2
    )

    # -----------------------------------
    # Forecast
    # -----------------------------------

    forecast = forecast_sales(df)

    forecast_values = [
        item["yhat"]
        for item in forecast
    ]

    avg_forecast = round(
        sum(forecast_values) / len(forecast_values),
        2
    )

    # -----------------------------------
    # Anomalies
    # -----------------------------------

    anomaly_result = detect_anomalies(df)

    anomaly_count = anomaly_result["total_anomalies"]
    # -----------------------------------
    # Monthly Revenue
    # -----------------------------------

    monthly_revenue = (
        df.groupby("month")["sales_amount"]
        .sum()
     .reset_index()
    )

    monthly_revenue_chart = monthly_revenue.to_dict(
        orient="records"
    )

    # -----------------------------------
    # Top Categories
    # -----------------------------------

    top_categories = (
        df.groupby("product_category")["sales_amount"]
        .sum()
        .sort_values(ascending=False)
        .head(5)
    )

    top_categories = [
        {
            "category": category,
            "revenue": float(revenue)
        }
        for category, revenue in top_categories.items()
    ]

    # -----------------------------------
    # Best Selling Products
    # -----------------------------------

    best_products = (
        df.groupby("product_name")["quantity"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
    )

    best_products = [
        {
            "product": product,
            "quantity": int(qty)
        }
        for product, qty in best_products.items()
    ]

    # -----------------------------------
    # Customer Segments
    # -----------------------------------

    customer_segments = (
        df.groupby("customer_segment")
        .size()
        .reset_index(name="count")
    )

    customer_segments = customer_segments.to_dict(
        orient="records"
    )

    return {

        "total_revenue": total_revenue,

        "growth_rate": growth_rate,

        "forecast_average": avg_forecast,

        "anomaly_count": anomaly_count,

        "forecast_chart": forecast_values,
        
        "monthly_revenue_chart": monthly_revenue_chart,

        "top_categories": top_categories,

        "best_products": best_products,

        "customer_segments": customer_segments
    }