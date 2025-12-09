from collections import defaultdict
from math import gcd

class Solution:
    def maxPoints(self, points: List[List[int]]) -> int:
        n = len(points)
        if n <= 2:
            return n
        
        res = 0
        for i in range(n):
            slope_count = defaultdict(int)
            duplicates = 1
            verticals = 0
            for j in range(i + 1, n):
                dx = points[j][0] - points[i][0]
                dy = points[j][1] - points[i][1]
                if dx == 0 and dy == 0:
                    duplicates += 1
                elif dx == 0:
                    verticals += 1
                else:
                    g = gcd(dy, dx)
                    slope = (dy // g, dx // g)
                    if slope[1] < 0:
                        slope = (-slope[0], -slope[1])
                    slope_count[slope] += 1
            max_slope = max(slope_count.values(), default=0)
            res = max(res, duplicates + max(max_slope, verticals))
        return res
