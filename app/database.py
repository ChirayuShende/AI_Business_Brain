from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base


# -----------------------------------
# MySQL Connection URL
# -----------------------------------

DATABASE_URL = (
    "mysql+pymysql://root:1234@localhost/ai_business_brain"
)

# Replace YOUR_PASSWORD


# -----------------------------------
# SQLAlchemy Engine
# -----------------------------------

engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

Base = declarative_base()

# -----------------------------------
# Dependency for database session
# -----------------------------------

def get_db():

    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()