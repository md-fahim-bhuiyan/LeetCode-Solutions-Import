from typing import List

class RideSharingSystem:

    def __init__(self):
        self.rds = []
        self.drs = []

    def addRider(self, riderId: int) -> None:
        self.rds.append(riderId)

    def addDriver(self, driverId: int) -> None:
        self.drs.append(driverId)

    def matchDriverWithRider(self) -> List[int]:
        if self.rds and self.drs:
            rdr = self.rds.pop(0)
            drv = self.drs.pop(0)
            return [drv, rdr]

        return [-1, -1]

    def cancelRider(self, riderId: int) -> None:
        if riderId in self.rds:
            self.rds.remove(riderId)