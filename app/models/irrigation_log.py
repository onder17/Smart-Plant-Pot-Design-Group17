
from sqlalchemy import Column, Integer, Float, String, DateTime, ForeignKey
from sqlalchemy.sql import func

from app.core.database import Base


class IrrigationLog(Base):

    __tablename__ = "irrigation_logs"

    # Primary Key
    id = Column(Integer, primary_key=True, index=True)

    # Foreign Key
    plant_id = Column(
        Integer,
        ForeignKey("plant.id"),
        nullable=False
    )

    # Irrigation Information
    duration_seconds = Column(Integer, nullable=False)

    amount_of_water = Column(Float, nullable=True)

    mode = Column(
        String(30),
        nullable=False,
        default="automatic",
        server_default="automatic"
        )

    # Irrigation Timestamp
    applied_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
        index=True
    )
