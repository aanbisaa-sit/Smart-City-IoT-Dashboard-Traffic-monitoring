"""Alert management with deduplication."""
from datetime import datetime, timedelta
from sqlalchemy.orm import Session
from smartcity.models.alert import Alert
from smartcity.config.constants import ALERT_COOLDOWN

def create_alert(db, alert_type, severity, zone, title, description):
    cutoff = datetime.utcnow() - timedelta(seconds=ALERT_COOLDOWN)
    if db.query(Alert).filter(Alert.alert_type == alert_type, Alert.zone == zone, Alert.created_at >= cutoff).first():
        return None
    a = Alert(alert_type=alert_type, severity=severity, zone=zone, title=title, description=description)
    db.add(a); db.commit(); return a

def resolve_alert(db, alert_id):
    a = db.query(Alert).filter(Alert.id == alert_id).first()
    if a: a.is_resolved = True; a.resolved_at = datetime.utcnow(); db.commit()
    return a

def get_active_alerts(db, zone=None):
    q = db.query(Alert).filter(Alert.is_resolved == False)
    if zone: q = q.filter(Alert.zone == zone)
    return q.order_by(Alert.created_at.desc()).limit(50).all()

def get_alert_stats(db, days=7):
    since = datetime.utcnow() - timedelta(days=days)
    total = db.query(Alert).filter(Alert.created_at >= since).count()
    resolved = db.query(Alert).filter(Alert.created_at >= since, Alert.is_resolved == True).count()
    return {"total": total, "resolved": resolved, "unresolved": total - resolved,
        "resolution_rate": round(resolved / total * 100, 1) if total > 0 else 0}
