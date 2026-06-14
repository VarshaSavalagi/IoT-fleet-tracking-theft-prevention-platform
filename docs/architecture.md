# IoT Fleet Tracking & Theft Prevention Platform

## System Architecture

Vehicle Simulator
        ↓
MQTT Publisher
        ↓
HiveMQ Broker
        ↓
MQTT Subscriber
        ↓
Geofence Engine
        ↓
Theft Detection Engine
        ↓
SQLite Database
        ↓
Analytics Engine
        ↓
Streamlit Dashboard

---

## Data Flow

Vehicle Location
    ↓
MQTT Message
    ↓
Subscriber
    ↓
Validation
    ↓
Geofence Check
    ↓
Alert Generation
    ↓
Database Storage
    ↓
Dashboard Visualization

---

## Core Modules

### GPS Simulator
Simulates real-time vehicle coordinates.

### MQTT Layer
Transfers telemetry data.

### Geofence Engine
Detects boundary violations.

### Theft Detection Engine
Detects unauthorized movement.

### Database
Stores vehicle telemetry and alerts.

### Dashboard
Displays fleet status and location.