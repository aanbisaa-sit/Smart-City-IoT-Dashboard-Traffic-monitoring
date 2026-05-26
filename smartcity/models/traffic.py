from datetime import datetime
from sqlalchemy import String, Float, Integer, DateTime, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from smartcity.database.connection import Base

class TrafficReading(Base):
    __tablename__ = "traffic_readings"
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    sensor_id: Mapped[str] = mapped_column(String(64), ForeignKey("sensors.sensor_id"), index=True)
    road_segment: Mapped[str] = mapped_column(String(128), index=True)
    vehicle_count: Mapped[int] = mapped_column(Integer)
    avg_speed_kmh: Mapped[float] = mapped_column(Float)
    congestion_level: Mapped[str] = mapped_column(String(16))
    direction: Mapped[str] = mapped_column(String(16))
    recorded_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, index=True)
    sensor = relationship("Sensor", back_populates="traffic_readings")
