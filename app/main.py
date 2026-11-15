from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from sqlalchemy import text
from app.core.database import get_db
from app.models.plant import Plant
from app.schemas.sensor_reading import SensorReadingCreate
from app.models.sensor_reading import SensorReading

app = FastAPI(
    title="Smart Plant Pot API - Group17",
    description="Backend API for the Smart Plant Pot project.",
    version="1.0.0"
)


@app.get("/")
def read_root():
    return {
        "message": "Smart Plant Pot Backend is running!"
    }


@app.get("/health")
def health_check():
    return {
        "status": "ok"
    }


@app.get("/db-check")
def database_check(db: Session = Depends(get_db)):
    result = db.execute(text("SELECT 1"))

    return {
        "database_status": "connected",
        "test_result": result.scalar()
    }


@app.get("/plants")
def get_plants(db: Session = Depends(get_db)):
    plants = db.query(Plant).all()

    return plants


@app.post("/sensor-readings", status_code=201)
def create_sensor_reading(
    reading: SensorReadingCreate,
    db: Session = Depends(get_db)
):
    db_reading = SensorReading(
        plant_id=reading.plant_id,
        soil_moisture=reading.soil_moisture,
        temperature=reading.temperature,
        light=reading.light
    )

    db.add(db_reading)
    db.commit()
    db.refresh(db_reading)

    return db_reading


@app.get("/sensor-readings")
def get_sensor_readings(db: Session = Depends(get_db)):
    readings = (
        db.query(SensorReading)
        .order_by(SensorReading.recorded_at.desc())
        .all()
    )

    return readings
