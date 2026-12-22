class MyCalendarTwo:

    def __init__(self):
        self.booked = []
        self.overlaps = []

    def book(self, start: int, end: int) -> bool:
        for s, e in self.overlaps:
            if max(s, start) < min(e, end):
                return False
        for s, e in self.booked:
            if max(s, start) < min(e, end):
                self.overlaps.append((max(s, start), min(e, end)))
        self.booked.append((start, end))
        return True
