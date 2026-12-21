import csv
import io
from fastapi.responses import StreamingResponse
from datetime import datetime, timedelta, timezone
from fastapi import FastAPI, Depends, Query
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from sqlalchemy import text, func
from app.core.database import get_db
from app.models.plant import Plant
from app.models.sensor_reading import SensorReading
from app.models.irrigation_log import IrrigationLog
from app.models.alert import Alert
from app.schemas.watering_log import WateringLogCreate, WateringLogResponse
from app.schemas.alert import AlertCreate, AlertResponse

from app.schemas.sensor_reading import SensorReadingCreate
from app.schemas.irrigation_log import (
    IrrigationLogCreate,
    IrrigationLogResponse
)


app = FastAPI(
    title="Smart Plant Pot API - Group17",
    description="Backend API for the Smart Plant Pot project.",
    version="1.0.0"
)


#CORS Configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173"
    ],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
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


#GET Irrigation Logs
@app.get("/irrigation-logs")
def get_irrigation_logs(
    limit: int = Query(default=10, ge=1, le=100),
    days: int | None = Query(default=None, ge=1, le=365),
    db: Session = Depends(get_db)
):
    query = db.query(IrrigationLog)

    # Filter irrigation logs by the last N days
    if days is not None:
        start_date = datetime.now(timezone.utc) - timedelta(days=days)
        query = query.filter(IrrigationLog.applied_at >= start_date)

    logs = (
        query
        .order_by(IrrigationLog.applied_at.desc())
        .limit(limit)
        .all()
    )

    return logs


#POST Irrigation Log
@app.post(
    "/irrigation-logs",
    response_model=IrrigationLogResponse,
    status_code=201
)
def create_irrigation_log(
    log: IrrigationLogCreate,
    db: Session = Depends(get_db)
):
    db_log = IrrigationLog(
        plant_id=log.plant_id,
        duration_seconds=log.duration_seconds,
        amount_of_water=log.amount_of_water,
        mode=log.mode
    )

    db.add(db_log)
    db.commit()
    db.refresh(db_log)

    return db_log


#POST Sensor Reading
@app.post("/sensor-readings", status_code=201)
def create_sensor_reading(
    reading: SensorReadingCreate,
    db: Session = Depends(get_db)
):
    db_reading = SensorReading(
        plant_id=reading.plant_id,
        soil_moisture=reading.soil_moisture,
        temperature=reading.temperature,
        light=reading.light,
        tank_status=reading.tank_status,
        sensor_status=reading.sensor_status
    )

    db.add(db_reading)
    db.commit()
    db.refresh(db_reading)

    return db_reading



# GET Sensor Readings
@app.get("/sensor-readings")
def get_sensor_readings(
    limit: int = Query(default=20, ge=1, le=100),
    days: int | None = Query(default=None, ge=1, le=365),
    db: Session = Depends(get_db)
):
    query = db.query(SensorReading)

    # Filter readings by the last N days
    if days is not None:
        start_date = datetime.now(timezone.utc) - timedelta(days=days)
        query = query.filter(SensorReading.recorded_at >= start_date)

    readings = (
        query
        .order_by(SensorReading.recorded_at.desc())
        .limit(limit)
        .all()
    )

    return readings



@app.post("/watering-logs", response_model=WateringLogResponse, status_code=201)
def create_watering_log(
    log: WateringLogCreate,
    db: Session = Depends(get_db)
):
    db_log = IrrigationLog(
        plant_id=log.plant_id,
        duration_seconds=log.duration_seconds,
        amount_of_water=log.amount_of_water,
        soil_moisture_before=log.soil_moisture_before,
        soil_moisture_after=log.soil_moisture_after,
        mode=log.mode
    )

    db.add(db_log)
    db.commit()
    db.refresh(db_log)

    return db_log


@app.post("/alerts", response_model=AlertResponse, status_code=201)
def create_alert(
    alert: AlertCreate,
    db: Session = Depends(get_db)
):
    db_alert = Alert(
        plant_id=alert.plant_id,
        alert_type=alert.alert_type,
        message=alert.message
    )

    db.add(db_alert)
    db.commit()
    db.refresh(db_alert)

    return db_alert


@app.get("/alerts", response_model=list[AlertResponse])
def get_alerts(
    limit: int = Query(default=10, ge=1, le=100),
    db: Session = Depends(get_db)
):
    return (
        db.query(Alert)
        .order_by(Alert.created_at.desc())
        .limit(limit)
        .all()
    )


@app.get("/weekly-summary")
def get_weekly_summary(db: Session = Depends(get_db)):
    # Calculate the last 7 days
    start_date = datetime.now(timezone.utc) - timedelta(days=7)

    # Irrigation statistics
    irrigation_stats = db.query(
        func.count(IrrigationLog.id),
        func.coalesce(func.sum(IrrigationLog.amount_of_water), 0),
        func.coalesce(func.sum(IrrigationLog.duration_seconds), 0)
    ).filter(
        IrrigationLog.applied_at >= start_date
    ).first()

    # Average soil moisture
    average_soil_moisture = db.query(
        func.avg(SensorReading.soil_moisture)
    ).filter(
        SensorReading.recorded_at >= start_date
    ).scalar()

    # Alert count
    alert_count = db.query(
        func.count(Alert.id)
    ).filter(
        Alert.created_at >= start_date
    ).scalar()

    return {
        "period": "last_7_days",
        "total_watering_count": irrigation_stats[0],
        "total_water_used": float(irrigation_stats[1]),
        "total_watering_duration_seconds": float(irrigation_stats[2]),
        "average_soil_moisture": (
            round(float(average_soil_moisture), 2)
            if average_soil_moisture is not None
            else None
        ),
        "total_alert_count": alert_count
    }


@app.get("/sensor-readings/export")
def export_sensor_readings(db: Session = Depends(get_db)):
    readings = (
        db.query(SensorReading)
        .order_by(SensorReading.recorded_at.desc())
        .all()
    )

    output = io.StringIO()
    writer = csv.writer(output)

    writer.writerow([
        "id",
        "plant_id",
        "soil_moisture",
        "temperature",
        "light",
        "tank_status",
        "sensor_status",
        "recorded_at"
    ])

    for reading in readings:
        writer.writerow([
            reading.id,
            reading.plant_id,
            reading.soil_moisture,
            reading.temperature,
            reading.light,
            reading.tank_status,
            reading.sensor_status,
            reading.recorded_at.isoformat()
            if reading.recorded_at else ""
        ])

    output.seek(0)

    return StreamingResponse(
        iter([output.getvalue()]),
        media_type="text/csv",
        headers={
            "Content-Disposition":
                "attachment; filename=sensor_readings.csv"
        }
    )

@app.get("/watering-logs/export")
def export_watering_logs(db: Session = Depends(get_db)):
    logs = (
        db.query(IrrigationLog)
        .order_by(IrrigationLog.applied_at.desc())
        .all()
    )

    output = io.StringIO()
    writer = csv.writer(output)

    writer.writerow([
        "id",
        "plant_id",
        "duration_seconds",
        "amount_of_water",
        "soil_moisture_before",
        "soil_moisture_after",
        "mode",
        "applied_at"
    ])

    for log in logs:
        writer.writerow([
            log.id,
            log.plant_id,
            log.duration_seconds,
            log.amount_of_water,
            log.soil_moisture_before,
            log.soil_moisture_after,
            log.mode,
            log.applied_at.isoformat()
            if log.applied_at else ""
        ])

    output.seek(0)

    return StreamingResponse(
        iter([output.getvalue()]),
        media_type="text/csv",
        headers={
            "Content-Disposition":
                "attachment; filename=watering_logs.csv"
        }
    )


