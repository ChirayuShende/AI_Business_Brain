from fastapi import FastAPI

from fastapi.middleware.cors import CORSMiddleware

from app.database import engine
from app.database import Base

# ==========================
# IMPORT MODELS
# ==========================

from app.models.user_model import User

from app.models.upload_model import UploadRecord

from app.models.prediction_model import PredictionRecord

from app.models.business_data_model import BusinessData

from app.models.dataset_model import Dataset

# ==========================
# IMPORT ROUTERS
# ==========================

from app.routes.api import router

from app.routes.auth import router as auth_router

from app.routes.analytics import (
    router as analytics_router
)

from app.routes import forecast
from app.routes import anomalies
from app.routes import report

from app.core.exceptions import global_exception_handler

from app.routes import history
from app.routes import dashboard
from app.routes import datasets

# ==========================
# CREATE TABLES
# ==========================

Base.metadata.create_all(bind=engine)

# ==========================
# FASTAPI APP
# ==========================

app = FastAPI(
    title="AI Business Brain"
)

# ==========================
# CORS
# ==========================

app.add_middleware(
    CORSMiddleware,

    allow_origins=[
        "http://localhost:5173"
    ],

    allow_credentials=True,

    allow_methods=["*"],

    allow_headers=["*"]
)

# ==========================
# ROUTERS
# ==========================

app.include_router(router)

app.include_router(auth_router)

app.include_router(
    analytics_router
)

app.include_router(
    forecast.router,
    tags=["Forecast"]
)
app.include_router(
    anomalies.router,
    tags=["Anomalies"]
)
app.include_router(
    report.router,
    tags=["Reports"]
)
app.add_exception_handler(
    Exception,
    global_exception_handler
)
app.include_router(history.router)
app.include_router(dashboard.router)
app.include_router(datasets.router)
# ==========================
# ROOT
# ==========================

@app.get("/")
def root():

    return {
        "message":
        "AI Business Brain Running Successfully"
    }