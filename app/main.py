from fastapi import FastAPI
from app.api.routes import router
from app.core.database import Base, engine

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Sensor Data Ingestion Service")

app.include_router(router)