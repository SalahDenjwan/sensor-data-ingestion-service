from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from app.models.reading import SensorReading, Sensor
from app.schemas.reading import SensorReadingCreate


def create_reading(db: Session, reading: SensorReadingCreate):
    try:
        sensor = db.query(Sensor).filter(Sensor.name == reading.sensor_id).first()

        if not sensor:
            sensor = Sensor(name=reading.sensor_id)
            db.add(sensor)
            db.flush() 

        db_reading = SensorReading(
            sensor_id=sensor.id,
            timestamp=reading.timestamp,
            reading=reading.reading
        )

        db.add(db_reading)
        db.commit()
        db.refresh(db_reading)

        return db_reading

    except IntegrityError as e:
        db.rollback()
        raise e

    except Exception as e:
        db.rollback()
        raise e