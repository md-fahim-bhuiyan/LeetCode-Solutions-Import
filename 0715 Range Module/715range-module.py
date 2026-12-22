import bisect

class RangeModule:
    def __init__(self):
        self.intervals = []

    def addRange(self, left: int, right: int) -> None:
        new_intervals = []
        placed = False
        for start, end in self.intervals:
            if end < left:  # current interval is completely before new
                new_intervals.append([start, end])
            elif start > right:  # current interval is completely after new
                if not placed:
                    new_intervals.append([left, right])
                    placed = True
                new_intervals.append([start, end])
            else:  # overlap
                left = min(left, start)
                right = max(right, end)
        if not placed:
            new_intervals.append([left, right])
        self.intervals = new_intervals

    def queryRange(self, left: int, right: int) -> bool:
        # binary search to find the interval which may cover `left`
        i = bisect.bisect_right(self.intervals, [left, float('inf')]) - 1
        if i >= 0 and self.intervals[i][0] <= left and self.intervals[i][1] >= right:
            return True
        return False

    def removeRange(self, left: int, right: int) -> None:
        new_intervals = []
        for start, end in self.intervals:
            if end <= left or start >= right:
                # no overlap
                new_intervals.append([start, end])
            else:
                # overlapping intervals
                if start < left:
                    new_intervals.append([start, left])
                if end > right:
                    new_intervals.append([right, end])
        self.intervals = new_intervals
