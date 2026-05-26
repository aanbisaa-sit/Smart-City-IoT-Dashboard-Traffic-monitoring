"""Traffic endpoints."""
from fastapi import APIRouter, Depends, Query
from smartcity.database.connection import get_db
from smartcity.services.traffic_engine import get_road_status, get_city_traffic_summary
from smartcity.auth import get_current_user

router = APIRouter(prefix="/traffic", tags=["traffic"])

@router.get("/status/{road_segment}")
def road_status(road_segment: str, minutes: int = Query(5, ge=1, le=60), db = Depends(get_db), _ = Depends(get_current_user)):
    return get_road_status(db, road_segment, minutes)

@router.get("/summary")
def city_summary(minutes: int = Query(15, ge=1, le=120), db = Depends(get_db), _ = Depends(get_current_user)):
    return {"traffic": get_city_traffic_summary(db, minutes)}
