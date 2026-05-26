"""Air quality monitoring service."""
from datetime import datetime, timedelta
from sqlalchemy.orm import Session
from sqlalchemy import func
from smartcity.models.air_quality import AirQualityReading
from smartcity.config.constants import AQI_GOOD, AQI_MODERATE, AQI_UNHEALTHY_SENSITIVE, AQI_UNHEALTHY

def classify_aqi(pm25: float) -> str:
    if pm25 <= AQI_GOOD: return "good"
    elif pm25 <= AQI_MODERATE: return "moderate"
    elif pm25 <= AQI_UNHEALTHY_SENSITIVE: return "unhealthy_sensitive"
    elif pm25 <= AQI_UNHEALTHY: return "unhealthy"
    return "hazardous"

def record_air_quality(db, sensor_id, zone, pm25, pm10, co2_ppm, no2_ppb, temperature_c, humidity_pct):
    r = AirQualityReading(sensor_id=sensor_id, zone=zone, pm25=pm25, pm10=pm10, co2_ppm=co2_ppm,
        no2_ppb=no2_ppb, temperature_c=temperature_c, humidity_pct=humidity_pct, aqi_category=classify_aqi(pm25))
    db.add(r); db.commit(); return r

def get_zone_air_quality(db: Session, zone: str, hours: int = 1):
    since = datetime.utcnow() - timedelta(hours=hours)
    r = db.query(func.avg(AirQualityReading.pm25), func.avg(AirQualityReading.pm10),
        func.avg(AirQualityReading.co2_ppm), func.count(AirQualityReading.id)
    ).filter(AirQualityReading.zone == zone, AirQualityReading.recorded_at >= since).first()
    if not r or r[3] == 0: return {"zone": zone, "status": "no_data"}
    pm = float(r[0] or 0)
    return {"zone": zone, "pm25": round(pm, 1), "pm10": round(float(r[1] or 0), 1),
        "co2_ppm": round(float(r[2] or 0), 1), "aqi_category": classify_aqi(pm)}
