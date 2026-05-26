from smartcity.services.sensor_manager import register_sensor
def test_register(db_session):
    s = register_sensor(db_session, "T-001", "Test", "traffic", 40.71, -74.00, "Downtown")
    assert s.sensor_id == "T-001"
def test_duplicate(db_session):
    register_sensor(db_session, "T-002", "First", "traffic", 40.71, -74.00, "Downtown")
    d = register_sensor(db_session, "T-002", "Second", "traffic", 40.71, -74.00, "Midtown")
    assert d.name == "First"
