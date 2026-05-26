from smartcity.services.air_quality_service import classify_aqi
def test_good(): assert classify_aqi(10) == "good"
def test_moderate(): assert classify_aqi(25) == "moderate"
def test_unhealthy(): assert classify_aqi(100) == "unhealthy"
def test_hazardous(): assert classify_aqi(300) == "hazardous"
