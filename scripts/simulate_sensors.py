#!/usr/bin/env python3
"""Simulate IoT sensor data."""
import json, time, random
import paho.mqtt.publish as publish
from datetime import datetime

ROADS = ["Main Street", "5th Avenue", "Highway 101", "Oak Lane", "Industrial Blvd"]

def run(broker="localhost", interval=5):
    print(f"Simulating sensors -> {broker}:1883")
    while True:
        for i, road in enumerate(ROADS):
            hour = datetime.utcnow().hour
            base = 30 + (20 if 7 <= hour <= 9 or 16 <= hour <= 19 else 0)
            payload = {"sensor_id": f"TRF-{i+1:03d}", "road_segment": road,
                "vehicle_count": max(0, base + random.randint(-15, 30)),
                "avg_speed_kmh": max(5, 55 - random.uniform(0, 30)),
                "direction": random.choice(["north","south","east","west"])}
            publish.single(f"smartcity/traffic/{payload['sensor_id']}", json.dumps(payload), hostname=broker)
        print(f"  [{datetime.utcnow().strftime('%H:%M:%S')}] Published {len(ROADS)} readings")
        time.sleep(interval)

if __name__ == "__main__": run()
