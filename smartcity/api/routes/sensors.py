"""Sensor endpoints."""
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from pydantic import BaseModel
from smartcity.database.connection import get_db
from smartcity.services.sensor_manager import register_sensor, get_all_sensors
from smartcity.auth import get_current_user, require_role

router = APIRouter(prefix="/sensors", tags=["sensors"])

class SensorCreate(BaseModel):
    sensor_id: str; name: str; sensor_type: str; latitude: float; longitude: float; zone: str

@router.post("/", status_code=201)
def create_sensor(data: SensorCreate, db = Depends(get_db), _ = Depends(require_role("admin", "operator"))):
    s = register_sensor(db, **data.model_dump())
    return {"sensor_id": s.sensor_id, "status": "registered"}

@router.get("/")
def list_sensors(sensor_type: str = None, db = Depends(get_db), _ = Depends(get_current_user)):
    sensors = get_all_sensors(db, sensor_type)
    return {"sensors": [{"sensor_id": s.sensor_id, "name": s.name, "type": s.sensor_type, "zone": s.zone} for s in sensors]}
