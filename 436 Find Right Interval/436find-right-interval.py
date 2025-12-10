import bisect

class Solution:
    def findRightInterval(self, intervals):
        n = len(intervals)
        # store (start, original index)
        starts = sorted((interval[0], i) for i, interval in enumerate(intervals))
        res = []

        for interval in intervals:
            end = interval[1]
            # binary search for leftmost start >= end
            idx = bisect.bisect_left(starts, (end, 0))
            if idx < n:
                res.append(starts[idx][1])
            else:
                res.append(-1)

        return res
