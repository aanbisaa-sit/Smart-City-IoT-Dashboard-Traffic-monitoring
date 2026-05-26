"""Analytics endpoints."""
from fastapi import APIRouter, Depends, Query
from smartcity.database.connection import get_db
from smartcity.services.analytics import get_traffic_trend, get_hourly_pattern
from smartcity.auth import get_current_user

router = APIRouter(prefix="/reports", tags=["reports"])

@router.get("/traffic-trend/{road_segment}")
def traffic_trend(road_segment: str, days: int = Query(7, ge=1, le=90), db = Depends(get_db), _ = Depends(get_current_user)):
    return {"road_segment": road_segment, "trend": get_traffic_trend(db, road_segment, days)}

@router.get("/hourly-pattern/{road_segment}")
def hourly_pattern(road_segment: str, days: int = Query(30, ge=1, le=180), db = Depends(get_db), _ = Depends(get_current_user)):
    return {"road_segment": road_segment, "pattern": get_hourly_pattern(db, road_segment, days)}
