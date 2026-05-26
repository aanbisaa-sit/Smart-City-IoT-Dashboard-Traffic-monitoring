from smartcity.services.analytics import get_traffic_trend, get_hourly_pattern
def test_trend_empty(db_session):
    assert get_traffic_trend(db_session, "No Road", 7) == []
def test_pattern_empty(db_session):
    assert get_hourly_pattern(db_session, "No Road", 30) == []
