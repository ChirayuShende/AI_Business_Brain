from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.auth.auth_bearer import get_current_user

from app.models.user_model import User
from app.models.dataset_model import Dataset
from app.models.upload_model import UploadRecord
from app.models.prediction_model import PredictionRecord

import pandas as pd
from app.ml.forecasting import forecast_sales
from app.ml.anomaly_detection import detect_anomalies
from app.services.data_service import get_user_dataframe


router = APIRouter()


@router.get("/user-dashboard")
def user_dashboard(
    db: Session = Depends(get_db),
    current_user: str = Depends(get_current_user)
):

    user = db.query(User).filter(
        User.email == current_user
    ).first()

    dataset_count = (
        db.query(Dataset)
        .filter(
            Dataset.user_id == user.id
        )
        .count()
    )

    prediction_count = (
        db.query(PredictionRecord)
        .filter(
            PredictionRecord.user_id == user.id
        )
        .count()
    )

    latest_prediction = (
        db.query(PredictionRecord)
        .filter(
            PredictionRecord.user_id == user.id
        )
        .order_by(
            PredictionRecord.created_at.desc()
        )
        .first()
    )

    return {
        "datasets": dataset_count,
        "predictions": prediction_count,
        "last_prediction":
            latest_prediction.created_at
            if latest_prediction
            else None
    }
    
@router.get("/dashboard-summary")
def dashboard_summary(
    db: Session = Depends(get_db),
    current_user: str = Depends(get_current_user)
):
    try:


        user = db.query(User).filter(
            User.email == current_user
        ).first()

        if not user:
            return {
                "success": False,
                "message": "User not found"
            }

        # dataset = (
        #     db.query(Dataset)
        #     .filter(
        #         Dataset.user_id == user.id
        #     )
        #     .order_by(
        #         Dataset.upload_date.desc()
        #     )
        #     .first()
        # )

        # if not dataset:
        #     return {
        #         "success": False,
        #         "message": "No dataset uploaded"
        #     }

        # df = pd.read_csv(dataset.filepath)
        
        df = get_user_dataframe(
            db,
            current_user
        )

        if df.empty:
            return {
                "success": False,
                "message": "No dataset uploaded"
            }

        total_revenue = float(
            df["sales_amount"].sum()
        )

        growth_rate = round(
            df["sales_amount"]
            .pct_change()
            .mean() * 100,
            2
        )

        print("=" * 50)
        print("DASHBOARD COLUMNS")
        print(df.columns.tolist())
        print("=" * 50)
        forecast = forecast_sales(df)

        anomaly_result = detect_anomalies(df)

        forecast_average = 0

        # if forecast:
        #     forecast_average = round(
        #         sum(
        #             item["yhat"]
        #             for item in forecast
        #         ) / len(forecast),
        #         2
        #     )

        if forecast and len(forecast) > 0:

            forecast_values = []

            for item in forecast:

                if isinstance(item, dict):

                    value = item.get("yhat")

                    if value is not None:
                        forecast_values.append(value)

            if forecast_values:

                forecast_average = round(
                    sum(forecast_values)
                    / len(forecast_values),
                    2
                )
        monthly_revenue = []

        if "transaction_date" in df.columns:

            df["transaction_date"] = pd.to_datetime(
                df["transaction_date"]
            )

            monthly_revenue = (
                df.groupby(
                    df["transaction_date"]
                    .dt.to_period("M")
                )["sales_amount"]
                .sum()
                .reset_index()
            )

            monthly_revenue["transaction_date"] = (
                monthly_revenue[
                    "transaction_date"
                ].astype(str)
            )

            monthly_revenue = (
                monthly_revenue.rename(
                    columns={
                        "transaction_date": "month"
                    }
                )
                .to_dict(
                    orient="records"
                )
            )

        top_categories = []

        if "product_category" in df.columns:

            top_categories = (
                df.groupby(
                    "product_category"
                )["sales_amount"]
                .sum()
                .sort_values(
                    ascending=False
                )
                .head(10)
                .reset_index()
            )

            top_categories = (
                top_categories.rename(
                    columns={
                        "product_category":
                        "category",

                        "sales_amount":
                        "revenue"
                    }
                )
                .to_dict(
                    orient="records"
                )
            )

        best_products = []

        if "product_name" in df.columns:

            best_products = (
                df.groupby(
                    "product_name"
                )["quantity"]
                .sum()
                .sort_values(
                    ascending=False
                )
                .head(10)
                .reset_index()
            )

            best_products = (
                best_products.rename(
                    columns={
                        "product_name":
                        "product"
                    }
                )
                .to_dict(
                    orient="records"
                )
            )

        customer_segments = []

        if "customer_segment" in df.columns:

            customer_segments = (
                df.groupby(
                    "customer_segment"
                )
                .size()
                .reset_index(
                    name="count"
                )
                .rename(
                    columns={
                        "customer_segment":
                        "segment"
                    }
                )
                .to_dict(
                    orient="records"
                )
            )

        return {

            "success": True,

            "total_revenue":
                total_revenue,

            "growth_rate":
                growth_rate,

            "forecast_average":
                forecast_average,

            "anomaly_count":
                anomaly_result.get(
                    "total_anomalies",
                    0
                ),

            "forecast_chart":
                forecast,

            "monthly_revenue_chart":
                monthly_revenue,

            "top_categories":
                top_categories,

            "best_products":
                best_products,

            "customer_segments":
                customer_segments
        }
        
    except Exception as e:

        import traceback

        print("\n")
        print("=" * 50)
        print("DASHBOARD ERROR")
        print(traceback.format_exc())
        print("=" * 50)
        print("\n")

        return {
            "success": False,
            "message": str(e)
        }