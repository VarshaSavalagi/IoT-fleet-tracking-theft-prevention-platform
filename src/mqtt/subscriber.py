import json

from datetime import datetime

import paho.mqtt.client as mqtt

from config import (
    MQTT_BROKER,
    MQTT_PORT,
    MQTT_TOPIC
)

from src.database.database import (
    insert_tracking_data
)

from src.geofence.geofence import (
    inside_geofence
)

from src.alerts.alert_manager import (
    generate_alerts
)

from src.services.tracking_service import (
    vehicle_state
)


# =====================================================
# MQTT Message Handler
# =====================================================

def on_message(client, userdata, msg):

    try:

        payload = json.loads(
            msg.payload.decode()
        )

        vehicle_id = payload["vehicle_id"]

        lat = payload["lat"]
        lon = payload["lon"]
        speed = payload["speed"]

        inside_zone = inside_geofence(
            lat,
            lon
        )

        theft_detected = vehicle_state.is_theft(
            vehicle_id,
            speed
        )

        alerts = generate_alerts(
            speed,
            inside_zone,
            theft_detected
        )

        alert_text = ",".join(alerts)

        print("\n" + "=" * 60)
        print("Vehicle Telemetry Received")
        print("=" * 60)

        print(f"Timestamp : {datetime.now()}")
        print(f"Vehicle ID: {vehicle_id}")
        print(f"Latitude  : {lat}")
        print(f"Longitude : {lon}")
        print(f"Speed     : {speed} km/h")

        print(
            f"Geofence  : {'INSIDE' if inside_zone else 'OUTSIDE'}"
        )

        print(
            f"Theft     : {'YES' if theft_detected else 'NO'}"
        )

        print(f"Alerts    : {alert_text}")

        insert_tracking_data(
            vehicle_id,
            str(datetime.now()),
            lat,
            lon,
            speed,
            alert_text
        )

        print("Database  : Record Saved")

    except Exception as e:

        print("\nERROR PROCESSING MESSAGE")
        print(e)


# =====================================================
# MQTT Client Setup
# =====================================================

client = mqtt.Client()

client.on_message = on_message

print("\nConnecting to MQTT Broker...")

client.connect(
    MQTT_BROKER,
    MQTT_PORT,
    60
)

print(f"Connected to {MQTT_BROKER}")

client.subscribe(
    MQTT_TOPIC
)

print(f"Subscribed to topic: {MQTT_TOPIC}")

print("\nListening for fleet telemetry...\n")

client.loop_forever()