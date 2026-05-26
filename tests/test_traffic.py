from smartcity.services.traffic_engine import classify_congestion
def test_low(): assert classify_congestion(10) == "low"
def test_moderate(): assert classify_congestion(50) == "moderate"
def test_high(): assert classify_congestion(80) == "high"
def test_gridlock(): assert classify_congestion(150) == "gridlock"
