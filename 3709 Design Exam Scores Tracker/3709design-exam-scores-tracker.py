from bisect import bisect_left, bisect_right

class ExamTracker:
    def __init__(self):
        self.times = []
        self.pref = [0]

    def record(self, time: int, score: int) -> None:
        self.times.append(time)
        self.pref.append(self.pref[-1] + score)

    def totalScore(self, startTime: int, endTime: int) -> int:
        l = bisect_left(self.times, startTime)
        r = bisect_right(self.times, endTime)
        if l >= r:
            return 0
        return self.pref[r] - self.pref[l]