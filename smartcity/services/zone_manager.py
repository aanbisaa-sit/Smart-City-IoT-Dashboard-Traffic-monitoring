"""Zone-based aggregation."""
from sqlalchemy.orm import Session
from sqlalchemy import func
from smartcity.models.sensor import Sensor

def get_zone_summary(db):
    results = db.query(Sensor.zone, func.count(Sensor.id)).filter(Sensor.is_active == True).group_by(Sensor.zone).all()
    return [{"zone": r[0], "sensor_count": r[1]} for r in results]

def get_zone_health(db):
    total = db.query(Sensor).filter(Sensor.is_active == True).count()
    from smartcity.services.sensor_manager import get_offline_sensors
    offline = len(get_offline_sensors(db))
    return {"total": total, "online": total - offline, "offline": offline,
        "health_pct": round((total - offline) / total * 100, 1) if total > 0 else 0}
