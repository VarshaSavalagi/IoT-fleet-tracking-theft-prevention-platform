import json
import time

import paho.mqtt.client as mqtt

from config import (
    MQTT_BROKER,
    MQTT_PORT,
    MQTT_TOPIC
)

from src.gps.gps_simulator import (
    GPSSimulator
)

client = mqtt.Client()

client.connect(
    MQTT_BROKER,
    MQTT_PORT,
    60
)

vehicles = [

    GPSSimulator(
        "VEHICLE_001",
        17.3297,
        76.8343
    ),

    GPSSimulator(
        "VEHICLE_002",
        17.3310,
        76.8360
    ),

    GPSSimulator(
        "VEHICLE_003",
        17.3330,
        76.8380
    ),

    GPSSimulator(
        "VEHICLE_004",
        17.3350,
        76.8400
    )
]

print("Fleet Simulation Started...\n")

while True:

    for vehicle in vehicles:

        data = vehicle.get_location()

        payload = json.dumps(data)

        client.publish(
            MQTT_TOPIC,
            payload
        )

        print(
            f"Published: {payload}"
        )

    time.sleep(3)