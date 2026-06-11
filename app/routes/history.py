from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.auth.auth_bearer import get_current_user

from app.models.user_model import User
from app.models.prediction_model import PredictionRecord

router = APIRouter()


@router.get("/prediction-history")
def prediction_history(
    db: Session = Depends(get_db),
    current_user: str = Depends(get_current_user)
):

    user = db.query(User).filter(
        User.email == current_user
    ).first()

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

    return [
        {
            "id": r.id,
            "forecast_summary": r.forecast_summary,
            "demand_summary": r.demand_summary,
            "anomaly_summary": r.anomaly_summary,
            "created_at": r.created_at
        }
        for r in records
    ]