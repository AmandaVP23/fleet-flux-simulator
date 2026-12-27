import os
from dotenv import load_dotenv

load_dotenv()
OSRM_SERVER_URL = os.environ["OSRM_SERVER_URL"].rstrip("/")
MQTT_CONFIG_TOPICS = ["fleet/config/devices", "fleet/config/routes"]
BACKEND_URL = os.getenv("BACKEND_URL", "https://localhost:8443").rstrip("/")
TICK_SECONDS = float(os.getenv("TICK_SECONDS", "5"))
MQTT_HOST = os.getenv("MQTT_HOST", "localhost")
MQTT_PORT = int(os.getenv("MQTT_PORT", "1883"))
MQTT_TOPIC_TELEMETRY_TEMPLATE = os.getenv("MQTT_TOPIC_TELEMETRY_TEMPLATE", "fleet/devices/{device_id}/telemetry")
MQTT_TOPIC_EVENTS_TEMPLATE = os.getenv("MQTT_TOPIC_EVENTS_TEMPLATE", "fleet/devices/{device_id}/events")
CLIENT_CERT =("certs/simulator.crt", "certs/simulator.key")
CA_CERT = "certs/ca.crt"