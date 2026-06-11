from fastapi import APIRouter
from fastapi import Depends
from fastapi.responses import FileResponse

from sqlalchemy.orm import Session

from app.database import get_db
from app.auth.auth_bearer import get_current_user

from app.services.data_service import get_user_dataframe

from app.ml.forecasting import forecast_sales
from app.ml.anomaly_detection import detect_anomalies

from app.services.insights import generate_business_insights

from app.services.pdf_service import generate_pdf_report

router = APIRouter()