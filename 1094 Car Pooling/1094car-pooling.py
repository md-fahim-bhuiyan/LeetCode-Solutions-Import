from collections import defaultdict
from sortedcontainers import SortedDict  # Efficient sorted map

class Solution:
    def carPooling(self, trips, capacity: int) -> bool:
        line = SortedDict()
        currentPassengers = 0

        for nPassengers, start, end in trips:
            line[start] = line.get(start, 0) + nPassengers
            line[end] = line.get(end, 0) - nPassengers

        for passengerChange in line.values():
            currentPassengers += passengerChange
            if currentPassengers > capacity:
                return False

        return True
