from sqlalchemy import (
    Column,
    Integer,
    Float,
    String,
    DateTime,
    ForeignKey
)

from app.database import Base


class BusinessData(Base):

    __tablename__ = "business_data"

    id = Column(Integer, primary_key=True, index=True)

    user_id = Column(Integer, ForeignKey("users.id"))

    transaction_date = Column(DateTime)

    sales_amount = Column(Float)

    quantity = Column(Integer)

    discount_pct = Column(Float)

    expense = Column(Float)

    product_category = Column(String(255))

    region = Column(String(255))

    unit_price = Column(Float)

    month = Column(Integer)

    day = Column(Integer)