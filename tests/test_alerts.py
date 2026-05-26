from smartcity.services.alert_manager import get_alert_stats
def test_empty_stats(db_session):
    s = get_alert_stats(db_session, days=7)
    assert s["total"] == 0
    assert s["resolution_rate"] == 0
