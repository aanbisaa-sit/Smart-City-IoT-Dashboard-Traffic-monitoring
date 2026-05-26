"""Predictive congestion analysis."""
from datetime import datetime, timedelta
from sqlalchemy.orm import Session
from sqlalchemy import func
from smartcity.models.traffic import TrafficReading
from smartcity.services.traffic_engine import classify_congestion

def predict_congestion(db, road_segment, target_hour):
    since = datetime.utcnow() - timedelta(days=30)
    r = db.query(func.avg(TrafficReading.vehicle_count), func.stddev(TrafficReading.vehicle_count)
    ).filter(TrafficReading.road_segment == road_segment, func.extract("hour", TrafficReading.recorded_at) == target_hour,
        TrafficReading.recorded_at >= since).first()
    if not r or r[0] is None: return {"prediction": "insufficient_data"}
    avg = float(r[0]); stddev = float(r[1] or 0)
    return {"road_segment": road_segment, "hour": target_hour, "predicted_vehicles": round(avg, 1),
        "confidence_range": [round(max(0, avg-stddev), 1), round(avg+stddev, 1)],
        "predicted_congestion": classify_congestion(int(avg))}
