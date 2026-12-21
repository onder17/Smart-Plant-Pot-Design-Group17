from datetime import datetime
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


class AlertCreate(BaseModel):
    plant_id: int = Field(gt=0)
    alert_type: Literal["TANK_EMPTY", "SENSOR_ERROR"]
    message: str = Field(min_length=1, max_length=500)


class AlertResponse(BaseModel):
    id: int
    plant_id: int
    alert_type: str
    message: str
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
