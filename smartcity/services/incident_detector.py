"""Anomaly and incident detection."""
from datetime import datetime, timedelta
from sqlalchemy.orm import Session
from sqlalchemy import func
from smartcity.models.traffic import TrafficReading

def detect_sudden_stop(db, road_segment, threshold_drop=30):
    now = datetime.utcnow()
    recent = db.query(func.avg(TrafficReading.avg_speed_kmh)).filter(
        TrafficReading.road_segment == road_segment, TrafficReading.recorded_at >= now - timedelta(minutes=2)).scalar()
    baseline = db.query(func.avg(TrafficReading.avg_speed_kmh)).filter(
        TrafficReading.road_segment == road_segment, TrafficReading.recorded_at >= now - timedelta(minutes=30),
        TrafficReading.recorded_at < now - timedelta(minutes=5)).scalar()
    if recent is None or baseline is None: return None
    drop = float(baseline) - float(recent)
    if drop >= threshold_drop:
        return {"type": "sudden_stop", "road_segment": road_segment, "baseline_speed": round(float(baseline), 1),
            "current_speed": round(float(recent), 1), "speed_drop": round(drop, 1),
            "severity": "critical" if drop > 50 else "warning"}
    return None
