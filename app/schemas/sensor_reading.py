from pydantic import BaseModel, Field


class SensorReadingCreate(BaseModel):
    plant_id: int = Field(gt=0)
    soil_moisture: float = Field(ge=0, le=100)
    temperature: float
    light: float = Field(ge=0)

    tank_status: str = Field(pattern="^(NORMAL|EMPTY)$")
    sensor_status: str = Field(pattern="^(HEALTHY|ERROR)$")
