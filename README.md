# 🚗 IoT Fleet Tracking & Theft Prevention Platform

An industry-oriented IoT and Telematics project that simulates real-time fleet tracking, vehicle monitoring, geofencing, theft detection, alert generation, and dashboard visualization using MQTT, SQLite, Streamlit, and GPS simulation.

This project demonstrates how modern fleet management companies monitor vehicles, detect suspicious movement, analyze routes, and generate alerts using IoT technologies.

---

# 📌 Overview

The IoT Fleet Tracking & Theft Prevention Platform is designed to track multiple vehicles in real time and detect unauthorized movement.

The system simulates GPS devices installed inside vehicles and continuously publishes location data through MQTT. The incoming telemetry is processed by a tracking engine that performs:

- Real-time tracking
- Geofence monitoring
- Overspeed detection
- Theft detection
- Alert generation
- Fleet analytics
- Dashboard visualization

The project follows a modular architecture similar to real-world telematics systems used in logistics and fleet management companies.

---

# ❗ Problem Statement

Vehicle theft, route deviation, and lack of real-time monitoring are major challenges in transportation and fleet management.

Traditional tracking systems often lack:

- Real-time visibility
- Automated theft alerts
- Geofence monitoring
- Fleet analytics
- Centralized dashboards

This project addresses these challenges by creating an IoT-based monitoring platform capable of:

- Tracking vehicle locations
- Detecting geofence violations
- Identifying suspicious movement
- Logging telemetry data
- Visualizing fleet activity

---

# 🎯 Objectives

- Monitor multiple vehicles simultaneously
- Simulate GPS tracking without hardware
- Implement MQTT-based telemetry communication
- Detect geofence breaches
- Detect vehicle theft conditions
- Store telemetry data in SQLite
- Visualize vehicle locations on maps
- Generate fleet analytics
- Create a GitHub-ready industry project

---

# 🏭 Industry Relevance

Similar systems are used by:

- Uber
- Ola
- Rapido
- DHL
- FedEx
- Amazon Logistics
- School Bus Tracking Systems
- Fleet Management Companies
- Vehicle Insurance Telematics Platforms

Industry Applications:

- Fleet Monitoring
- Route Optimization
- Theft Prevention
- Driver Monitoring
- Vehicle Usage Analytics
- Logistics Tracking
- School Bus Monitoring
- Asset Tracking

---

# 🛠 Components Used

## Software Components

| Component | Purpose |
|------------|------------|
| Python | Core Development |
| MQTT | Real-time Messaging |
| HiveMQ Broker | Message Broker |
| SQLite | Data Storage |
| Streamlit | Dashboard |
| Folium | Interactive Maps |
| Pandas | Data Analysis |
| JSON | Data Exchange |

---

## Hardware Components (Real Implementation)

| Component | Purpose |
|------------|------------|
| ESP32 | IoT Controller |
| NEO-6M GPS | GPS Tracking |
| Relay Module | Engine Locking |
| Buzzer | Alert System |
| LED | Status Indication |
| GSM Module | SMS Alerts |
| Vehicle Battery | Power Source |

---

# 🏗 System Architecture

```text
Vehicle Simulator
        │
        ▼
MQTT Publisher
        │
        ▼
HiveMQ Broker
        │
        ▼
MQTT Subscriber
        │
        ▼
Geofence Engine
        │
        ▼
Theft Detection Engine
        │
        ▼
Alert Manager
        │
        ▼
SQLite Database
        │
        ▼
Analytics Engine
        │
        ▼
Streamlit Dashboard
```

---

# 🚀 Features

## Real-Time Vehicle Tracking

- GPS Coordinate Monitoring
- Live Vehicle Locations
- Fleet Tracking

---

## MQTT Communication

- Publisher/Subscriber Model
- Real-Time Data Transfer
- Scalable Architecture

---

## Geofencing

- Safe Zone Definition
- Boundary Monitoring
- Geofence Breach Detection

---

## Theft Detection

Vehicle is considered suspicious when:

- Vehicle is locked
- Vehicle starts moving

Generated Alert:

```text
THEFT_ALERT
```

---

## Overspeed Detection

Speed Threshold:

```text
70 km/h
```

Generated Alert:

```text
OVERSPEED
```

---

## Database Logging

Stores:

- Vehicle ID
- Timestamp
- Latitude
- Longitude
- Speed
- Alerts

---

## Fleet Monitoring

Supports multiple vehicles:

```text
VEHICLE_001
VEHICLE_002
VEHICLE_003
VEHICLE_004
```

---

## Interactive Dashboard

Displays:

- Fleet Summary
- Vehicle Table
- Alert Statistics
- Live Vehicle Map

---

# 📂 Project Structure

```text
IoT-Vehicle-Tracking-Theft-Prevention-System/

├── src/
│   ├── gps/
│   ├── mqtt/
│   ├── database/
│   ├── geofence/
│   ├── alerts/
│   ├── analytics/
│   ├── reports/
│   └── services/
│
├── dashboard/
│
├── data/
│
├── docs/
│
├── tests/
│
├── images/
│
├── README.md
├── requirements.txt
├── config.py
└── main.py
```

---

# ⚙️ Setup

## Clone Repository

```bash
git clone https://github.com/VarshaSavalagi/IoT-fleet-tracking-theft-prevention-platform.git
```

```bash
cd IoT-Vehicle-Tracking-Theft-Prevention-System
```

---

## Create Virtual Environment

```bash
python -m venv venv
```

Activate:

### Windows

```bash
venv\Scripts\activate
```

### Linux/Mac

```bash
source venv/bin/activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

# ▶ Execution

## Step 1

Initialize Database

```bash
python main.py
```

---

## Step 2

Start MQTT Subscriber

```bash
python -m src.mqtt.subscriber
```

---

## Step 3

Start GPS Simulator Publisher

```bash
python -m src.mqtt.publisher
```

---

## Step 4

Launch Dashboard

```bash
streamlit run dashboard/streamlit_dashboard.py
```

---

# 📊 Dashboard

Dashboard includes:

## Fleet Summary

- Total Records
- Vehicle Count
- Alert Count

---

## Vehicle Monitoring Table

Displays:

- Vehicle ID
- Latitude
- Longitude
- Speed
- Alert Status

---

## Fleet Map

Interactive map showing:

- Vehicle Positions
- Speed
- Alert Information

---

## Recent Telemetry

Shows latest incoming telemetry records.

---

# 📄 Sample Output

## MQTT Subscriber

```text
============================================================
Vehicle Telemetry Received
============================================================

Vehicle ID: VEHICLE_003
Latitude  : 17.335607
Longitude : 76.838910
Speed     : 57 km/h

Geofence  : OUTSIDE
Theft     : YES

Alerts    :
GEOFENCE_BREACH,THEFT_ALERT

Database  : Record Saved
```

---

## MQTT Publisher

```text
Published:
{
 "vehicle_id":"VEHICLE_001",
 "lat":17.3297,
 "lon":76.8343,
 "speed":45
}
```

---

# 📈 Future Improvements

## Real Hardware Integration

- ESP32
- NEO-6M GPS
- SIM800L GSM Module

---

## Route History Tracking

- Vehicle Route Playback
- Trip Analytics

---

## Advanced Analytics

- Distance Travelled
- Fuel Estimation
- Driver Behavior Analysis

---

## Cloud Deployment

- AWS IoT Core
- Azure IoT Hub
- Google Cloud IoT

---

## Mobile Application

- Android App
- iOS App

---

## AI-Based Theft Detection

- Behavior Analysis
- Route Prediction
- Anomaly Detection

---

# 🧪 Testing

Tested Features:

- MQTT Communication
- GPS Simulation
- Geofence Detection
- Theft Detection
- Database Logging
- Dashboard Visualization

---

# 🎓 Learning Outcomes

This project demonstrates:

- IoT System Design
- MQTT Messaging
- Fleet Tracking
- GPS Simulation
- Database Design
- Dashboard Development
- Geofencing Logic
- Theft Detection Logic
- Real-Time Analytics

---

