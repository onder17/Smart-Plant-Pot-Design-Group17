from app.core.database import Base, engine
from app.models import (
    ProjectMember,
    Plant,
    SensorReading,
    IrrigationLog
)

Base.metadata.create_all(bind=engine)

print("Database tables created successfully!")