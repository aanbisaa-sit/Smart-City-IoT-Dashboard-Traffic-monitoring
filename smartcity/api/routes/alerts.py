"""Alert endpoints."""
from fastapi import APIRouter, Depends, Query
from smartcity.database.connection import get_db
from smartcity.services.alert_manager import get_active_alerts, resolve_alert, get_alert_stats
from smartcity.auth import get_current_user, require_role

router = APIRouter(prefix="/alerts", tags=["alerts"])

@router.get("/")
def list_alerts(zone: str = None, db = Depends(get_db), _ = Depends(get_current_user)):
    alerts = get_active_alerts(db, zone)
    return {"alerts": [{"id": a.id, "type": a.alert_type, "severity": a.severity, "zone": a.zone, "title": a.title} for a in alerts]}

@router.put("/{alert_id}/resolve")
def resolve(alert_id: int, db = Depends(get_db), _ = Depends(require_role("admin", "operator"))):
    a = resolve_alert(db, alert_id)
    return {"status": "resolved" if a else "not_found"}

@router.get("/stats")
def stats(days: int = Query(7, ge=1, le=90), db = Depends(get_db), _ = Depends(get_current_user)):
    return get_alert_stats(db, days)
