"""Zone configuration."""
ZONES = {
    "Downtown": {"lat_range": (40.700, 40.725), "lon_range": (-74.020, -73.990), "speed_limit": 30},
    "Midtown": {"lat_range": (40.745, 40.770), "lon_range": (-74.000, -73.975), "speed_limit": 40},
    "Highway": {"lat_range": (40.755, 40.775), "lon_range": (-73.990, -73.970), "speed_limit": 100},
    "Residential": {"lat_range": (40.720, 40.745), "lon_range": (-74.010, -73.985), "speed_limit": 25},
    "Industrial": {"lat_range": (40.720, 40.740), "lon_range": (-74.090, -74.060), "speed_limit": 50},
}
def get_zone_for_coordinates(lat, lon):
    for name, b in ZONES.items():
        if b["lat_range"][0] <= lat <= b["lat_range"][1] and b["lon_range"][0] <= lon <= b["lon_range"][1]:
            return name
    return None
