class VehicleState:

    def __init__(self):

        self.vehicle_status = {

            "VEHICLE_001": False,
            "VEHICLE_002": False,
            "VEHICLE_003": True,
            "VEHICLE_004": False
        }

    def is_theft(
            self,
            vehicle_id,
            speed):

        locked = self.vehicle_status.get(
            vehicle_id,
            False
        )

        return locked and speed > 5


vehicle_state = VehicleState()