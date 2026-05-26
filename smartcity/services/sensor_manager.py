"""Sensor management."""
from datetime import datetime, timedelta
from sqlalchemy.orm import Session
from smartcity.models.sensor import Sensor

def register_sensor(db, sensor_id, name, sensor_type, latitude, longitude, zone):
    existing = db.query(Sensor).filter(Sensor.sensor_id == sensor_id).first()
    if existing: return existing
    s = Sensor(sensor_id=sensor_id, name=name, sensor_type=sensor_type, latitude=latitude, longitude=longitude, zone=zone)
    db.add(s); db.commit(); return s

def get_offline_sensors(db, threshold_minutes=5):
    cutoff = datetime.utcnow() - timedelta(minutes=threshold_minutes)
    return db.query(Sensor).filter(Sensor.is_active == True, (Sensor.last_heartbeat == None) | (Sensor.last_heartbeat < cutoff)).all()

def get_all_sensors(db, sensor_type=None):
    q = db.query(Sensor).filter(Sensor.is_active == True)
    if sensor_type: q = q.filter(Sensor.sensor_type == sensor_type)
    return q.all()
