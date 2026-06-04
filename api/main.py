from fastapi import FastAPI

from ingestion import router as ingestion_router
from metrics import router as metrics_router
from funnel import router as funnel_router
from anomalies import router as anomalies_router

app = FastAPI()

app.include_router(ingestion_router)
app.include_router(metrics_router)
app.include_router(funnel_router)
app.include_router(anomalies_router)


@app.get("/")
def root():
    return {"message": "Store Intelligence API Running"}