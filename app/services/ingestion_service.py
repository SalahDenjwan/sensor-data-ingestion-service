from sqlalchemy.orm import Session
from app.schemas.reading import SensorReadingCreate
from app.crud.reading import create_reading

def ingest_sensor_data(db: Session, payload: SensorReadingCreate):
    # i can add any checks i want depending on the task
    return create_reading(db, payload)