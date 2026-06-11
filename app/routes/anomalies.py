from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.auth.auth_bearer import get_current_user

from app.services.data_service import get_user_dataframe
from app.ml.anomaly_detection import detect_anomalies

router = APIRouter()

@router.get("/anomalies")
def get_anomalies(
    db: Session = Depends(get_db),
    current_user: str = Depends(get_current_user)
):

    df = get_user_dataframe(
        db,
        current_user
    )

    result = detect_anomalies(df)

    return result