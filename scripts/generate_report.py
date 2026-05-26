#!/usr/bin/env python3
"""Generate CSV reports."""
import csv
from datetime import datetime, timedelta
from smartcity.database.connection import get_session_factory
from smartcity.models.traffic import TrafficReading

def export_traffic_csv(output="traffic_report.csv", days=7):
    factory = get_session_factory(); db = factory()
    since = datetime.utcnow() - timedelta(days=days)
    readings = db.query(TrafficReading).filter(TrafficReading.recorded_at >= since).all()
    with open(output, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["timestamp","road_segment","vehicle_count","avg_speed","congestion","direction"])
        for r in readings:
            w.writerow([r.recorded_at, r.road_segment, r.vehicle_count, r.avg_speed_kmh, r.congestion_level, r.direction])
    db.close()
    print(f"Exported {len(readings)} records to {output}")

if __name__ == "__main__": export_traffic_csv()
