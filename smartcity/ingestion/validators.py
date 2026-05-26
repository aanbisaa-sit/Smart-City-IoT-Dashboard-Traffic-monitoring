"""Data validators."""
from pydantic import BaseModel, Field

class TrafficPayload(BaseModel):
    sensor_id: str
    road_segment: str
    vehicle_count: int = Field(ge=0)
    avg_speed_kmh: float = Field(ge=0, le=200)
    direction: str

class AirQualityPayload(BaseModel):
    sensor_id: str
    zone: str
    pm25: float = Field(ge=0)
    pm10: float = Field(ge=0)
    co2_ppm: float = Field(ge=0)
    temperature_c: float
    humidity_pct: float
