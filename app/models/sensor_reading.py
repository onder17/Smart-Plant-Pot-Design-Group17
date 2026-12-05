from sqlalchemy import Column, Integer, Float, DateTime, ForeignKey, String
from sqlalchemy.sql import func

from app.core.database import Base


class SensorReading(Base):
    __tablename__ = "sensor_readings"

    # Primary Key
    id = Column(Integer, primary_key=True, index=True)

    # Foreign Key
    plant_id = Column(
        Integer,
        ForeignKey("plant.id"),
        nullable=False
    )

    # Sensor Measurements
    soil_moisture = Column(Float, nullable=False)
    temperature = Column(Float, nullable=False)
    light = Column(Float, nullable=False)

    # Sensor and Tank Status
    tank_status = Column(
        String(20),
        nullable=False,
        default="NORMAL"
    )

    sensor_status = Column(
        String(20),
        nullable=False,
        default="HEALTHY"
    )

    # Measurement Timestamp
    recorded_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
        index=True
    )
