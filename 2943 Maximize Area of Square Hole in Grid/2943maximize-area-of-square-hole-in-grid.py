class Solution:
    def maximizeSquareHoleArea(self, n: int, m: int, hBars: list[int], vBars: list[int]) -> int:
        gap = min(self.max_continuous_gap(hBars), self.max_continuous_gap(vBars))
        return gap * gap

    def max_continuous_gap(self, bars: list[int]) -> int:
        bars.sort()
        res = 2
        running_gap = 2
        for i in range(1, len(bars)):
            if bars[i] == bars[i - 1] + 1:
                running_gap += 1
            else:
                running_gap = 2
            res = max(res, running_gap)
        return res