"""Air quality endpoints."""
from fastapi import APIRouter, Depends, Query
from smartcity.database.connection import get_db
from smartcity.services.air_quality_service import get_zone_air_quality
from smartcity.auth import get_current_user

router = APIRouter(prefix="/air-quality", tags=["air_quality"])

@router.get("/zone/{zone}")
def zone_quality(zone: str, hours: int = Query(1, ge=1, le=72), db = Depends(get_db), _ = Depends(get_current_user)):
    return get_zone_air_quality(db, zone, hours)
