from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
import logging

from app.schemas.reading import SensorReadingCreate
from app.services.ingestion_service import ingest_sensor_data
from app.core.database import SessionLocal

router = APIRouter()

logger = logging.getLogger(__name__)


# db dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# endpoint
@router.post("/ingest")
def ingest(reading: SensorReadingCreate, db: Session = Depends(get_db)):
    try:
        result = ingest_sensor_data(db, reading)

        return {
            "message": "Reading stored successfully",
            "data": {
                "id": result.id
            }
        }

    # duplicate  for unique constraint
    except IntegrityError:
        raise HTTPException(
            status_code=400,
            detail="Duplicate reading for this sensor and timestamp"
        )

    # unexpected errors
    except Exception as e:
        logger.error("Unexpected error occurred", exc_info=True)

        raise HTTPException(
            status_code=500,
            detail="Internal server error"
        )


@router.get("/health")
def health_check():
    return {"status": "ok"}