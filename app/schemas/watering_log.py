from pydantic import BaseModel, ConfigDict, Field
from datetime import datetime
from typing import Literal, Optional


class WateringLogCreate(BaseModel):
    plant_id: int = Field(gt=0)
    duration_seconds: float = Field(gt=0)
    amount_of_water: float = Field(gt=0)
    soil_moisture_before: float = Field(ge=0, le=100)
    soil_moisture_after: float = Field(ge=0, le=100)
    mode: Literal["AUTO", "MANUAL"] = "AUTO"


class WateringLogResponse(BaseModel):
    id: int
    plant_id: int
    duration_seconds: float
    amount_of_water: Optional[float]
    soil_moisture_before: Optional[float]
    soil_moisture_after: Optional[float]
    mode: str
    applied_at: datetime

    model_config = ConfigDict(from_attributes=True)