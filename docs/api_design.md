# Internal API Design

## Vehicle Telemetry Message

Topic:

vehicle_tracking/demo

Payload:

```json
{
  "vehicle_id": "VEHICLE_001",
  "lat": 17.3297,
  "lon": 76.8343,
  "speed": 45
}
```

---

## Alert Types

### NORMAL

Vehicle operating normally.

### OVERSPEED

Speed exceeds threshold.

### GEOFENCE_BREACH

Vehicle left permitted zone.

### THEFT_ALERT

Locked vehicle detected in motion.

---

## Database Schema

Table: tracking

| Column |
|----------|
| id |
| vehicle_id |
| timestamp |
| latitude |
| longitude |
| speed |
| alert |