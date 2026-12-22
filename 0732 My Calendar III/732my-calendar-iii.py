from sortedcontainers import SortedDict

class MyCalendarThree:

    def __init__(self):
        self.timeline = SortedDict()

    def book(self, start: int, end: int) -> int:
        self.timeline[start] = self.timeline.get(start, 0) + 1
        self.timeline[end] = self.timeline.get(end, 0) - 1
        ongoing = 0
        max_booking = 0
        for delta in self.timeline.values():
            ongoing += delta
            max_booking = max(max_booking, ongoing)
        return max_booking
