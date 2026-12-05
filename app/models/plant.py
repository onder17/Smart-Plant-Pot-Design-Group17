from sqlalchemy import Column, Integer, String, Float

from app.core.database import Base


class Plant(Base):
    __tablename__ = "plant"

    # Primary Key
    id = Column(Integer, primary_key=True, index=True)

    # Plant Information
    plant_name = Column(String(100), nullable=False)

    # Ideal Plant Conditions
    min_soil_moisture = Column(Float, nullable=False, default=30.0)
    max_soil_moisture = Column(Float, nullable=False, default=45.0)

    max_temperature = Column(Float, nullable=False)

    min_light_lux = Column(Float, nullable=False)
