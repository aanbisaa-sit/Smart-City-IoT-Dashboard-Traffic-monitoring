"""FastAPI application."""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from smartcity.api.routes import traffic, sensors, alerts, air_quality, auth, reports
from smartcity.database.connection import Base, get_engine

app = FastAPI(title="Smart City IoT Dashboard", version="0.1.0")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])
app.include_router(auth.router, prefix="/api/v1")
app.include_router(traffic.router, prefix="/api/v1")
app.include_router(sensors.router, prefix="/api/v1")
app.include_router(alerts.router, prefix="/api/v1")
app.include_router(air_quality.router, prefix="/api/v1")
app.include_router(reports.router, prefix="/api/v1")

@app.on_event("startup")
def startup():
    Base.metadata.create_all(get_engine())

@app.get("/health")
def health():
    return {"status": "healthy", "service": "smartcity-iot-dashboard"}
