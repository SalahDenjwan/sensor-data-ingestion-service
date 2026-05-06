from pydantic import BaseModel, Field
from datetime import datetime

class SensorReadingCreate(BaseModel):
    sensor_id: str
    timestamp: datetime
    reading: float = Field(gt=0)  #  for validation 