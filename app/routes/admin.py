from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.auth.auth_bearer import get_current_user

from app.models.user_model import User
from app.models.dataset_model import Dataset
from app.models.prediction_model import PredictionRecord

router = APIRouter()


@router.get("/admin-stats")
def admin_stats(
    db: Session = Depends(get_db)
):

    total_users = db.query(User).count()

    total_datasets = db.query(Dataset).count()

    total_predictions = (
        db.query(PredictionRecord)
        .count()
    )

    return {
        "users": total_users,
        "datasets": total_datasets,
        "predictions": total_predictions
    }