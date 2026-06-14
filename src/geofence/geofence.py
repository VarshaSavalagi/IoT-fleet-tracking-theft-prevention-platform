from math import radians
from math import sin
from math import cos
from math import sqrt
from math import atan2

SAFE_LAT = 17.3297
SAFE_LON = 76.8343

RADIUS_METERS = 200


def distance(lat1, lon1, lat2, lon2):

    earth_radius = 6371000

    dlat = radians(lat2 - lat1)
    dlon = radians(lon2 - lon1)

    a = (
        sin(dlat / 2) ** 2
        +
        cos(radians(lat1))
        *
        cos(radians(lat2))
        *
        sin(dlon / 2) ** 2
    )

    c = 2 * atan2(
        sqrt(a),
        sqrt(1 - a)
    )

    return earth_radius * c


def inside_geofence(lat, lon):

    dist = distance(
        SAFE_LAT,
        SAFE_LON,
        lat,
        lon
    )

    return dist <= RADIUS_METERS