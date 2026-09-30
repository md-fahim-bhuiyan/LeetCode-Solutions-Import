class Solution:
    def countIntersectingIntervals(self, intervals: list[list[int]]) -> int:
        n = len(intervals)
        starts = sorted(x[0] for x in intervals)
        
        non_overlapping = 0
        for start, end in intervals:
            idx = bisect.bisect_right(starts, end)
            non_overlapping += n - idx
            
        total_pairs = n * (n - 1) // 2
        return total_pairs - non_overlapping