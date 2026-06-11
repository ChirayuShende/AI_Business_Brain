from fastapi import APIRouter, UploadFile, File, Depends, HTTPException
from fastapi.responses import FileResponse
from sqlalchemy.orm import Session
from sqlalchemy import func

import pandas as pd

from app.database import get_db
from app.models.upload_model import UploadRecord
from app.models.prediction_model import PredictionRecord

from app.utils.preprocess import preprocess_data

from app.ml.forecasting import forecast_sales
from app.ml.demand import demand_prediction
from app.ml.anomaly_detection import detect_anomalies

from app.services.insights import generate_business_insights
from app.services.pdf_service import generate_pdf_report

from app.auth.auth_bearer import get_current_user

import os

from app.models.dataset_model import Dataset
from app.models.user_model import User

from app.services.data_service import get_user_dataframe
from app.core.logger import logger
from app.services.health_score import calculate_health_score
from app.services.recommendation_engine import (
    generate_recommendations
)
from app.services.excel_service import (
    generate_excel_report
)

from app.services.health_score import (
    calculate_health_score
)

from app.services.recommendation_engine import (
    generate_recommendations
)

router = APIRouter()

# -----------------------------------
# Global dataframe
# -----------------------------------



# -----------------------------------
# Upload API
# -----------------------------------

@router.post("/upload")
async def upload_file(
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    current_user: str = Depends(get_current_user)
):

    # -----------------------------------
    # Get logged-in user
    # -----------------------------------

    user = db.query(User).filter(
        User.email == current_user
    ).first()

    if not user:
        logger.warning(
            f"Upload attempted by unknown user: {current_user}"
        )
        return {
            "error": "User not found"
        }

    # -----------------------------------
    # Create user upload folder
    # -----------------------------------

    user_folder = f"uploads/users/{user.id}"

    os.makedirs(
        user_folder,
        exist_ok=True
    )

    filepath = os.path.join(
        user_folder,
        file.filename
    )

    # -----------------------------------
    # Read uploaded file ONCE
    # -----------------------------------

    contents = await file.read()

    # Save file to disk

    with open(filepath, "wb") as f:
        f.write(contents)

    # -----------------------------------
    # Load dataframe from saved file
    # -----------------------------------

    df = pd.read_csv(filepath)
    print("CSV COLUMNS:", list(df.columns))
    required_columns = {
        "transaction_date",
        "sales_amount",
        "quantity",
        "discount_pct"
    }

    uploaded_columns = set(df.columns)

    missing_columns = list(
        required_columns - uploaded_columns
    )
    print("REQUIRED:", required_columns)
    print("UPLOADED:", uploaded_columns)
    print("MISSING:", missing_columns)

    if missing_columns:
        logger.warning(
            f"Invalid dataset uploaded by user={user.id}. "
            f"Missing columns: {missing_columns}"
        )
        return {
            "success": False,
            "message": "Dataset validation failed",
            "missing_columns": missing_columns
        }
    # -----------------------------------
    # Validate dataset
    # -----------------------------------

    if df.empty:
        logger.warning(
            f"Empty dataset uploaded by user={user.id}"
        )
        return {
            "error": "Uploaded CSV is empty"
        }
    try:
        pd.to_datetime(
            df["transaction_date"]
        )
    except Exception:
        logger.warning(
        f"Invalid date format uploaded by user={user.id}"
        )
        return {
            "error": "transaction_date must contain valid dates"
        }
    # -----------------------------------
    # Optional preprocessing
    # -----------------------------------

    df = preprocess_data(df)
    rows, cols = df.shape

    # -----------------------------------
    # Save upload history
    # -----------------------------------

    upload_record = UploadRecord(
        filename=file.filename
    )

    db.add(upload_record)

    # -----------------------------------
    # Remove old dataset record
    # One dataset per user for now
    # -----------------------------------

    old_dataset = db.query(Dataset).filter(
        Dataset.user_id == user.id
    ).first()

    if old_dataset:
        db.delete(old_dataset)
        db.commit()
        logger.info(
            f"Dataset uploaded successfully "
            f"user={user.id} "
            f"rows={rows} "
            f"cols={cols}"
        )

    # -----------------------------------
    # Save dataset record
    # -----------------------------------

    dataset = Dataset(
        user_id=user.id,
        filename=file.filename,
        filepath=filepath
    )

    db.add(dataset)

    db.commit()
    logger.info(
        f"Dataset uploaded successfully "
        f"user={user.id} "
        f"rows={rows} "
        f"cols={cols}"
    )

    logger.info(
        f"Dataset uploaded by user={user.id} "
        f"filename={file.filename}"
    )
    return {
        "success": True,
        "message": "Dataset uploaded successfully",
        "rows": rows,
        "columns": cols,
        "filename": file.filename
    }
    
# -----------------------------------
# Preview API
# -----------------------------------

@router.get("/preview")
def preview_dataset(
    db: Session = Depends(get_db),
    current_user: str = Depends(get_current_user)
):

    df = get_user_dataframe(
        db,
        current_user
    )

    if df.empty:
        return {
            "error": "No dataset found"
        }

    return df.head().to_dict(
        orient="records"
    )

# -----------------------------------
# Forecast API
# -----------------------------------

@router.get("/forecast")
def forecast(
    db: Session = Depends(get_db),
    current_user: str = Depends(get_current_user)
):

    df = get_user_dataframe(
        db,
        current_user
    )

    if df.empty:
        logger.warning(
    f"No dataset found for user={current_user}"
)
        return {
            "error": "No dataset found"
        }

    result = forecast_sales(df)
    logger.info(
        f"Forecast generated for user={current_user}"
    )

    return {
        "forecast": result
    }
# -----------------------------------
# Demand Prediction API
# -----------------------------------

@router.get("/demand")
def demand(db: Session = Depends(get_db),current_user: str = Depends(get_current_user)):

    df = get_user_dataframe(
        db,
        current_user
    )

    if df.empty:
        logger.warning(
    f"No dataset found for user={current_user}"
)
        return {
            "error": "No dataset found"
        }

    result = demand_prediction(df)
    logger.info(
        f"Demand prediction generated for user={current_user}"
    )
    return {
        "success": True,
        "demand": result
    }


# -----------------------------------
# Anomaly Detection API
# -----------------------------------

@router.get("/anomaly")
def anomaly(db: Session = Depends(get_db),current_user: str = Depends(get_current_user)):

    df = get_user_dataframe(
        db,
        current_user
    )

    if df.empty:
        logger.warning(
    f"No dataset found for user={current_user}"
)
        return {
            "error": "No dataset found"
        }


    result = detect_anomalies(df)
    logger.info(
        f"Anomaly detection generated for user={current_user}"
    )

    return {
        "success": True,
        "demand": result
    }


# -----------------------------------
# Business Insights API
# -----------------------------------

@router.get("/insights")
def insights(
    db: Session = Depends(get_db),
    current_user: str = Depends(get_current_user)
):

    try:

        user = (
            db.query(User)
            .filter(User.email == current_user)
            .first()
        )

        if not user:
            return {
                "success": False,
                "message": "User not found",
                "insights": []
            }

        df = get_user_dataframe(
            db,
            current_user
        )

        if df.empty:
            return {
                "success": False,
                "message": "No dataset found",
                "insights": []
            }

        forecast_result = forecast_sales(df)

        demand_result = demand_prediction(df)

        anomaly_result = detect_anomalies(df)

        insights_list = generate_business_insights(
            forecast_result,
            demand_result,
            anomaly_result
        )

        prediction_record = PredictionRecord(
            user_id=user.id,
            forecast_summary=f"Forecast records: {len(forecast_result)}",
            demand_summary=f"MAE: {demand_result['mean_absolute_error']}",
            anomaly_summary=f"Total anomalies: {anomaly_result['total_anomalies']}",
            insights="\n".join(insights_list)
        )

        db.add(prediction_record)
        db.commit()
        db.refresh(prediction_record)

        return {
            "success": True,
            "insights": insights_list,
            "saved_prediction_id": prediction_record.id
        }

    except Exception as e:

        logger.error(
            f"Insights API Error: {str(e)}"
        )

        return {
            "success": False,
            "message": str(e),
            "insights": []
        }

@router.get("/prediction-history")
def prediction_history(
    db: Session = Depends(get_db),
    current_user: str = Depends(get_current_user)
):

    user = db.query(User).filter(
        User.email == current_user
    ).first()

    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    records = (
        db.query(PredictionRecord)
        .filter(
            PredictionRecord.user_id == user.id
        )
        .order_by(
            PredictionRecord.created_at.desc()
        )
        .all()
    )

    return {
        "total_reports": len(records),
        "history": [
            {
                "id": record.id,
                "forecast_summary": record.forecast_summary,
                "demand_summary": record.demand_summary,
                "anomaly_summary": record.anomaly_summary,
                "created_at": record.created_at
            }
            for record in records
        ]
    }
@router.get("/history/{prediction_id}")
def history_details(
    prediction_id: int,
    db: Session = Depends(get_db),
    current_user: str = Depends(get_current_user)
):

    user = db.query(User).filter(
        User.email == current_user
    ).first()

    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    record = (
        db.query(PredictionRecord)
        .filter(
            PredictionRecord.id == prediction_id,
            PredictionRecord.user_id == user.id
        )
        .first()
    )

    if not record:
        raise HTTPException(
            status_code=404,
            detail="Report not found"
        )

    return {
        "id": record.id,
        "forecast_summary": record.forecast_summary,
        "demand_summary": record.demand_summary,
        "anomaly_summary": record.anomaly_summary,
        "insights": record.insights.split("\n"),
        "created_at": record.created_at
    }

@router.get("/health-score")
def health_score(
    db: Session = Depends(get_db),
    current_user: str = Depends(get_current_user)
):

    df = get_user_dataframe(
        db,
        current_user
    )

    if df.empty:
        return {
            "error": "No dataset found"
        }

    demand_result = demand_prediction(df)

    anomaly_result = detect_anomalies(df)

    result = calculate_health_score(
        df,
        demand_result,
        anomaly_result
    )

    return result
@router.get("/analytics-summary")
def analytics_summary(
    db: Session = Depends(get_db),
    current_user: str = Depends(get_current_user)
):

    user = db.query(User).filter(
        User.email == current_user
    ).first()

    if not user:
        return {
            "error": "User not found"
        }

    total_uploads = (
        db.query(UploadRecord)
        .count()
    )

    total_reports = (
        db.query(PredictionRecord)
        .count()
    )

    total_datasets = (
        db.query(Dataset)
        .count()
    )

    total_users = (
        db.query(User)
        .count()
    )

    return {
        "total_uploads": total_uploads,
        "total_reports": total_reports,
        "total_datasets": total_datasets,
        "total_users": total_users
    }
@router.get("/recommendations")
def recommendations(
    db: Session = Depends(get_db),
    current_user: str = Depends(get_current_user)
):

    df = get_user_dataframe(
        db,
        current_user
    )

    if df.empty:
        return {
            "error": "No dataset found"
        }

    forecast_result = forecast_sales(df)

    demand_result = demand_prediction(df)

    anomaly_result = detect_anomalies(df)

    recommendations = (
        generate_recommendations(
            forecast_result,
            demand_result,
            anomaly_result
        )
    )

    return {
        "recommendations": recommendations
    }
       
@router.get("/download-report")
def download_report(
    db: Session = Depends(get_db),
    current_user: str = Depends(get_current_user)
):

    df = get_user_dataframe(
        db,
        current_user
    )

    forecast = forecast_sales(df)

    anomalies = detect_anomalies(df)
    demand_result = demand_prediction(df)
    insights = generate_business_insights(forecast,demand_result,anomalies)
    logger.info(
        f"Business insights generated for user={current_user}"
    )
    stats = {
        "total_revenue":
            float(df["sales_amount"].sum()),

        "growth_rate":
            round(
                df["sales_amount"]
                .pct_change()
                .mean() * 100,
                2
            ),

        "forecast_average":
            round(
                sum(
                    item["yhat"]
                    for item in forecast
                ) / len(forecast),
                2
            ),

        "anomaly_count":
            anomalies["total_anomalies"]
    }

    pdf_path = "business_report.pdf"

    generate_pdf_report(
        pdf_path,
        stats,
        insights,
        forecast
    )
    logger.info(
        f"PDF report downloaded by user={current_user}"
    )
    return FileResponse(
        pdf_path,
        media_type="application/pdf",
        filename="business_report.pdf"
    )
    
@router.get("/download-excel")
def download_excel(
    db: Session = Depends(get_db),
    current_user: str = Depends(get_current_user)
):

    # -----------------------------------
    # Load User Dataset
    # -----------------------------------

    df = get_user_dataframe(
        db,
        current_user
    )

    if df.empty:
        return {
            "error": "No dataset found"
        }

    # -----------------------------------
    # Run ML Pipelines
    # -----------------------------------

    forecast = forecast_sales(df)

    anomalies = detect_anomalies(df)

    demand_result = demand_prediction(df)

    recommendations = generate_recommendations(
        forecast,
        demand_result,
        anomalies
    )

    health_score = calculate_health_score(
        df,
        demand_result,
        anomalies
    )

    # -----------------------------------
    # Statistics
    # -----------------------------------

    stats = {
        "total_revenue":
            float(df["sales_amount"].sum()),

        "growth_rate":
            round(
                df["sales_amount"]
                .pct_change()
                .mean() * 100,
                2
            ),

        "forecast_average":
            round(
                sum(
                    item["yhat"]
                    for item in forecast
                ) / len(forecast),
                2
            ),

        "anomaly_count":
            anomalies["total_anomalies"]
    }

    # -----------------------------------
    # Generate Excel File
    # -----------------------------------

    excel_path = "business_report.xlsx"

    generate_excel_report(
        filepath=excel_path,
        stats=stats,
        forecast=forecast,
        anomalies=anomalies,
        recommendations=recommendations,
        health_score=health_score
    )

    logger.info(
        f"Excel report generated for user={current_user}"
    )

    # -----------------------------------
    # Return File
    # -----------------------------------

    return FileResponse(
        path=excel_path,
        media_type=(
            "application/vnd.openxmlformats-officedocument."
            "spreadsheetml.sheet"
        ),
        filename="business_report.xlsx"
    )
    
@router.get("/dataset-info")
def dataset_info(
    db: Session = Depends(get_db),
    current_user: str = Depends(get_current_user)
):

    user = db.query(User).filter(
        User.email == current_user
    ).first()

    if not user:
        return {
            "error": "User not found"
        }

    dataset = db.query(Dataset).filter(
        Dataset.user_id == user.id
    ).first()

    if not dataset:
        return {
            "error": "No dataset uploaded"
        }

    df = pd.read_csv(
        dataset.filepath
    )

    return {
        "filename": dataset.filename,
        "rows": int(df.shape[0]),
        "columns": int(df.shape[1]),
        "column_names": list(df.columns)
    }