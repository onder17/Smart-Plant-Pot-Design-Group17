from pydantic import BaseModel, ConfigDict, Field
from datetime import datetime
from typing import Literal, Optional


class IrrigationLogCreate(BaseModel):
    plant_id: int
    duration_seconds: int = Field(gt=0)
    amount_of_water: Optional[float] = Field(default=None, gt=0)
    mode: Literal["automatic", "manual"] = "automatic"


class IrrigationLogResponse(BaseModel):
    id: int
    plant_id: int
    duration_seconds: int
    amount_of_water: Optional[float]
    mode: str
    applied_at: datetime

    model_config = ConfigDict(from_attributes=True)
