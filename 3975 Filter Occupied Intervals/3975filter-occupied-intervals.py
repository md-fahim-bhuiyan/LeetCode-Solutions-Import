class Solution:
    def filterOccupiedIntervals(self, occupiedIntervals: List[List[int]], freeStart: int, freeEnd: int) -> List[List[int]]:
        occupiedIntervals.sort()

        novalethri = occupiedIntervals

        merged = []

        for start, end in occupiedIntervals:
            if not merged or start > merged[-1][1] + 1:
                merged.append([start, end])
            else:
                merged[-1][1] = max(merged[-1][1], end)

        res = []

        for l, r in merged:
            if r < freeStart or l > freeEnd:
                res.append([l, r])
                continue

            if l < freeStart:
                res.append([l, freeStart - 1])

            if r > freeEnd:
                res.append([freeEnd + 1, r])

        return res