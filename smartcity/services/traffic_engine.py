"""Real-time traffic monitoring engine."""
from datetime import datetime, timedelta
from sqlalchemy.orm import Session
from sqlalchemy import func
from smartcity.models.traffic import TrafficReading
from smartcity.config.constants import TRAFFIC_LOW, TRAFFIC_MODERATE, TRAFFIC_HIGH, TRAFFIC_GRIDLOCK

def classify_congestion(count: int) -> str:
    if count >= TRAFFIC_GRIDLOCK: return "gridlock"
    elif count >= TRAFFIC_HIGH: return "high"
    elif count >= TRAFFIC_MODERATE: return "moderate"
    return "low"

def record_traffic_reading(db, sensor_id, road_segment, vehicle_count, avg_speed_kmh, direction):
    r = TrafficReading(sensor_id=sensor_id, road_segment=road_segment, vehicle_count=vehicle_count,
        avg_speed_kmh=avg_speed_kmh, congestion_level=classify_congestion(vehicle_count), direction=direction)
    db.add(r); db.commit(); return r

def get_road_status(db: Session, road_segment: str, minutes: int = 5):
    since = datetime.utcnow() - timedelta(minutes=minutes)
    r = db.query(func.avg(TrafficReading.vehicle_count), func.avg(TrafficReading.avg_speed_kmh),
        func.count(TrafficReading.id)).filter(TrafficReading.road_segment == road_segment,
        TrafficReading.recorded_at >= since).first()
    if not r or r[2] == 0: return {"road_segment": road_segment, "status": "no_data"}
    return {"road_segment": road_segment, "avg_vehicles": round(float(r[0] or 0), 1),
        "avg_speed_kmh": round(float(r[1] or 0), 1), "congestion_level": classify_congestion(int(r[0] or 0))}

def get_city_traffic_summary(db: Session, minutes: int = 15):
    since = datetime.utcnow() - timedelta(minutes=minutes)
    results = db.query(TrafficReading.road_segment, func.avg(TrafficReading.vehicle_count),
        func.avg(TrafficReading.avg_speed_kmh), func.count(TrafficReading.id)
    ).filter(TrafficReading.recorded_at >= since).group_by(TrafficReading.road_segment).all()
    return [{"road_segment": r[0], "avg_vehicles": round(float(r[1] or 0), 1),
        "avg_speed_kmh": round(float(r[2] or 0), 1), "congestion_level": classify_congestion(int(r[1] or 0))}
        for r in sorted(results, key=lambda x: float(x[1] or 0), reverse=True)]
