from sqlalchemy import Column, Integer, Float, String, DateTime, ForeignKey
from sqlalchemy.sql import func

from app.core.database import Base


class IrrigationLog(Base):
    __tablename__ = "irrigation_logs"

    id = Column(Integer, primary_key=True, index=True)

    plant_id = Column(
        Integer,
        ForeignKey("plant.id"),
        nullable=False
    )

    duration_seconds = Column(Float, nullable=False)

    amount_of_water = Column(Float, nullable=True)

    soil_moisture_before = Column(Float, nullable=True)

    soil_moisture_after = Column(Float, nullable=True)

    mode = Column(
        String(30),
        nullable=False,
        default="AUTO",
        server_default="AUTO"
    )

    applied_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
        index=True
    )
