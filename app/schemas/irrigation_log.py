from pydantic import BaseModel, ConfigDict, Field
from datetime import datetime
from typing import Literal, Optional


class IrrigationLogCreate(BaseModel):
    plant_id: int = Field(gt=0)
    duration_seconds: float = Field(gt=0)
    amount_of_water: Optional[float] = Field(default=None, gt=0)

    soil_moisture_before: Optional[float] = Field(default=None, ge=0, le=100)
    soil_moisture_after: Optional[float] = Field(default=None, ge=0, le=100)

    mode: Literal["AUTO", "MANUAL", "automatic", "manual"] = "AUTO"


class IrrigationLogResponse(BaseModel):
    id: int
    plant_id: int
    duration_seconds: float
    amount_of_water: Optional[float]
    soil_moisture_before: Optional[float]
    soil_moisture_after: Optional[float]
    mode: str
    applied_at: datetime

    model_config = ConfigDict(from_attributes=True)
