class Solution:
    def intersectionSizeTwo(self, intervals: list[list[int]]) -> int:
        intervals.sort(key=lambda x: (x[1], -x[0]))
        ans = 0
        mx = second = -1
        for s, e in intervals:
            if mx >= s and second >= s:
                continue
            if mx >= s:
                second = mx
                mx = e
                ans += 1
            else:
                second = e - 1
                mx = e
                ans += 2
        return ans
