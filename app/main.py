from fastapi import FastAPI
from app.gold_service import router as gold_router

app = FastAPI(title="MyServices API")

app.include_router(gold_router, prefix="/gold", tags=["Gold"])