"""Historical analytics."""
from datetime import datetime, timedelta
from sqlalchemy.orm import Session
from sqlalchemy import func, extract
from smartcity.models.traffic import TrafficReading

def get_traffic_trend(db, road_segment, days=7):
    since = datetime.utcnow() - timedelta(days=days)
    results = db.query(func.date(TrafficReading.recorded_at), func.avg(TrafficReading.vehicle_count),
        func.avg(TrafficReading.avg_speed_kmh)).filter(TrafficReading.road_segment == road_segment,
        TrafficReading.recorded_at >= since).group_by(func.date(TrafficReading.recorded_at)).all()
    return [{"date": str(r[0]), "avg_vehicles": round(float(r[1] or 0), 1), "avg_speed_kmh": round(float(r[2] or 0), 1)} for r in results]

def get_hourly_pattern(db, road_segment, days=30):
    since = datetime.utcnow() - timedelta(days=days)
    results = db.query(extract("hour", TrafficReading.recorded_at), func.avg(TrafficReading.vehicle_count)
    ).filter(TrafficReading.road_segment == road_segment, TrafficReading.recorded_at >= since
    ).group_by(extract("hour", TrafficReading.recorded_at)).all()
    return [{"hour": int(r[0]), "avg_vehicles": round(float(r[1] or 0), 1)} for r in results]
