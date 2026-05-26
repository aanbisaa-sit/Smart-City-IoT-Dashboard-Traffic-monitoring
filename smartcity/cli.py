"""CLI tool."""
import click
from smartcity.database.connection import Base, get_engine, get_session_factory
from smartcity.models import Sensor, User

@click.group()
def cli():
    """Smart City IoT Dashboard CLI."""
    pass

@cli.command()
def init_db():
    Base.metadata.create_all(get_engine())
    click.echo("Database tables created.")

@cli.command()
def seed():
    from smartcity.services.sensor_manager import register_sensor
    from passlib.context import CryptContext
    factory = get_session_factory(); db = factory()
    sensors = [("TRF-001","Main St Camera","traffic",40.7128,-74.0060,"Downtown"),
        ("TRF-002","5th Ave Sensor","traffic",40.7580,-73.9855,"Midtown"),
        ("AQ-001","Downtown Air","air_quality",40.7130,-74.0055,"Downtown")]
    for sid,name,stype,lat,lon,zone in sensors:
        register_sensor(db, sid, name, stype, lat, lon, zone)
    pwd = CryptContext(schemes=["bcrypt"], deprecated="auto")
    db.add(User(username="admin", email="admin@smartcity.io", hashed_password=pwd.hash("admin123"), role="admin"))
    db.commit()
    click.echo(f"Seeded {len(sensors)} sensors and admin user.")

@cli.command()
def sensor_status():
    factory = get_session_factory(); db = factory()
    for s in db.query(Sensor).all():
        click.echo(f"  {'🟢' if s.is_active else '🔴'} {s.sensor_id:10} {s.name:25} {s.zone}")
    db.close()

if __name__ == "__main__": cli()
