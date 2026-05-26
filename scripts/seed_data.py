#!/usr/bin/env python3
"""Seed realistic sample data."""
import random
from datetime import datetime, timedelta
from smartcity.database.connection import Base, get_engine, get_session_factory
from smartcity.models import TrafficReading
from smartcity.services.sensor_manager import register_sensor
from smartcity.services.traffic_engine import classify_congestion

ROADS = [("Main Street","Downtown"),("5th Avenue","Midtown"),("Highway 101","Highway"),("Oak Lane","Residential"),("Industrial Blvd","Industrial")]

def seed():
    Base.metadata.create_all(get_engine())
    factory = get_session_factory(); db = factory()
    for i,(road,zone) in enumerate(ROADS):
        register_sensor(db, f"TRF-{i+1:03d}", f"{road} Sensor", "traffic", 40.71+random.uniform(-0.05,0.05), -74.00+random.uniform(-0.05,0.05), zone)
    now = datetime.utcnow(); count = 0
    for day in range(7):
        for minute in range(0, 1440, 5):
            ts = now - timedelta(days=day, minutes=minute)
            hour = ts.hour
            for road,zone in ROADS:
                base = 30 + (20 if 7<=hour<=9 or 16<=hour<=19 else 0)
                v = max(0, base + random.randint(-15, 25))
                s = max(5, 50 - v*0.3 + random.uniform(-5,5))
                db.add(TrafficReading(sensor_id=f"TRF-{ROADS.index((road,zone))+1:03d}", road_segment=road,
                    vehicle_count=v, avg_speed_kmh=round(s,1), congestion_level=classify_congestion(v),
                    direction=random.choice(["north","south","east","west"]), recorded_at=ts))
                count += 1
    db.commit(); db.close()
    print(f"Seeded {count} data points across 7 days.")

if __name__ == "__main__": seed()
