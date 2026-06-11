from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.auth.auth_bearer import get_current_user
from app.services.data_service import get_user_dataframe
from app.ml.forecasting import forecast_sales

router = APIRouter()

@router.get("/forecast")
def get_forecast(
    db: Session = Depends(get_db),
    current_user: str = Depends(get_current_user)
):

    df = get_user_dataframe(
        db,
        current_user
    )

    forecast = forecast_sales(df)

    return {
        "forecast": forecast
    }