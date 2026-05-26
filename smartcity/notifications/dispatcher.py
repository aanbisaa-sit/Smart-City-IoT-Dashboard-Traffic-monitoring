"""Alert dispatchers."""
import structlog, httpx
from smartcity.config.settings import get_settings
logger = structlog.get_logger()

def send_slack_alert(message):
    s = get_settings()
    if not hasattr(s, "slack_webhook_url") or not s.slack_webhook_url: return False
    try: return httpx.post(s.slack_webhook_url, json={"text": message}, timeout=10).status_code == 200
    except: return False

def dispatch_alert(alert_type, severity, zone, title, description):
    msg = f"[{severity.upper()}] {title}\nZone: {zone}\n{description}"
    send_slack_alert(msg)
    logger.info("alert_dispatched", type=alert_type, severity=severity)
