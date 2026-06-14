def generate_alerts(
        speed,
        inside_zone,
        theft_detected):

    alerts = []

    if not inside_zone:

        alerts.append(
            "GEOFENCE_BREACH"
        )

    if speed > 70:

        alerts.append(
            "OVERSPEED"
        )

    if theft_detected:

        alerts.append(
            "THEFT_ALERT"
        )

    if not alerts:

        alerts.append(
            "NORMAL"
        )

    return alerts