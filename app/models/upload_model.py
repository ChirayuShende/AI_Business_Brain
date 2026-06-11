from sqlalchemy import Column, Integer, String, DateTime
from datetime import datetime

from app.database import Base


class UploadRecord(Base):

    __tablename__ = "upload_records"

    id = Column(Integer, primary_key=True, index=True)

    filename = Column(String(255))

    upload_time = Column(
        DateTime,
        default=datetime.utcnow
    )