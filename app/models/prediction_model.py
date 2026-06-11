from sqlalchemy import (
    Column,
    Integer,
    Text,
    DateTime,
    ForeignKey
)

from datetime import datetime

from app.database import Base


class PredictionRecord(Base):

    __tablename__ = "prediction_records"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    user_id = Column(
        Integer,
        ForeignKey("users.id")
    )

    forecast_summary = Column(Text)

    demand_summary = Column(Text)

    anomaly_summary = Column(Text)

    insights = Column(Text)

    created_at = Column(
        DateTime,
        default=datetime.utcnow
    )