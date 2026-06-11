from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.auth.auth_bearer import get_current_user

from app.models.user_model import User
from app.models.dataset_model import Dataset

router = APIRouter()


@router.get("/my-datasets")
def my_datasets(
    db: Session = Depends(get_db),
    current_user: str = Depends(get_current_user)
):

    user = db.query(User).filter(
        User.email == current_user
    ).first()

    datasets = (
        db.query(Dataset)
        .filter(
            Dataset.user_id == user.id
        )
        .all()
    )

    return [
        {
            "id": d.id,
            "filename": d.filename,
            "filepath": d.filepath
        }
        for d in datasets
    ]
    
@router.delete("/dataset/{dataset_id}")
def delete_dataset(
    dataset_id: int,
    db: Session = Depends(get_db),
    current_user: str = Depends(get_current_user)
):

    user = db.query(User).filter(
        User.email == current_user
    ).first()

    dataset = (
        db.query(Dataset)
        .filter(
            Dataset.id == dataset_id,
            Dataset.user_id == user.id
        )
        .first()
    )

    if not dataset:
        return {
            "error": "Dataset not found"
        }

    db.delete(dataset)
    db.commit()

    return {
        "message": "Dataset deleted"
    }