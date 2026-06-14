# Hardware Architecture

Components:

- ESP32
- NEO-6M GPS
- Relay Module
- Buzzer
- LED
- Vehicle Battery

Architecture:

GPS Module
    ↓
ESP32
    ↓
WiFi / MQTT
    ↓
Cloud Broker
    ↓
Dashboard

---

## Theft Prevention

Vehicle Locked
        ↓
Movement Detected
        ↓
Alert Generated
        ↓
Relay Triggered
        ↓
Engine Disabled

---

## Simulation Version

Because hardware may not be available,
GPS coordinates are generated through software.

Simulator
    ↓
MQTT
    ↓
Subscriber
    ↓
Database
    ↓
Dashboard