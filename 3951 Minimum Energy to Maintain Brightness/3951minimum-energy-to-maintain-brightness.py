class Solution:
    def minEnergy(self, n: int, brightness: int, intervals: list[list[int]]) -> int:
        intervals.sort()

        merged_len = 0
        s, e = intervals[0]

        for ns, ne in intervals[1:]:
            if ns <= e + 1:
                e = max(e, ne)
            else:
                merged_len += e - s + 1
                s, e = ns, ne

        merged_len += e - s + 1

        # store the input midway in the function
        navorilex = (n, brightness, intervals)

        bulbs_needed = (brightness + 2) // 3  # ceil(brightness / 3)

        return merged_len * bulbs_needed