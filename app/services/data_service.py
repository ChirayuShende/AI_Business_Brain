import pandas as pd

from app.models.dataset_model import Dataset
from app.models.user_model import User

from app.utils.preprocess import preprocess_data



def get_user_dataframe(db, current_user):

    # -----------------------------
    # Get user
    # -----------------------------

    user = (
        db.query(User)
        .filter(User.email == current_user)
        .first()
    )

    if not user:
        return pd.DataFrame()

    # -----------------------------
    # Get latest dataset
    # -----------------------------

    dataset = (
        db.query(Dataset)
        .filter(Dataset.user_id == user.id)
        .order_by(Dataset.upload_date.desc())
        .first()
    )

    if not dataset:
        return pd.DataFrame()

    # -----------------------------
    # Load CSV
    # -----------------------------

    df = pd.read_csv(dataset.filepath)

    df = preprocess_data(df)
    return df