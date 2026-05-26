"""MQTT subscriber for IoT data."""
import json, structlog, paho.mqtt.client as mqtt
from smartcity.config.settings import get_settings
logger = structlog.get_logger()
_handlers = {}

def register_handler(suffix, handler):
    _handlers[suffix] = handler

def on_connect(client, userdata, flags, rc, properties=None):
    client.subscribe("smartcity/#")
    logger.info("mqtt_connected", rc=rc)

def on_message(client, userdata, msg):
    try: payload = json.loads(msg.payload.decode())
    except: return
    for suffix, handler in _handlers.items():
        if suffix in msg.topic:
            try: handler(payload)
            except Exception as e: logger.error("handler_error", error=str(e))
            return

def start_mqtt_client():
    s = get_settings()
    client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
    client.on_connect = on_connect
    client.on_message = on_message
    client.connect(s.mqtt_broker_host, s.mqtt_broker_port, 60)
    client.loop_start()
    return client
