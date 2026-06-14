import random


class GPSSimulator:

    def __init__(
            self,
            vehicle_id,
            latitude,
            longitude):

        self.vehicle_id = vehicle_id

        self.latitude = latitude
        self.longitude = longitude

    def get_location(self):

        self.latitude += random.uniform(
            -0.0005,
            0.0005
        )

        self.longitude += random.uniform(
            -0.0005,
            0.0005
        )

        return {
            "vehicle_id": self.vehicle_id,
            "lat": self.latitude,
            "lon": self.longitude,
            "speed": random.randint(10, 90)
        }