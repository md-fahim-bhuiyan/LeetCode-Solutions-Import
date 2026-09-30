class Solution:
    def maxEarnings(self, meetings: list[list[int]]) -> int:
        meetings.sort(key=lambda m: m[1])
        ends = [e for _, e, _ in meetings]
        best = [-inf]
        ans = -inf
        for s, e, r in meetings:
            cur = r - e + s + max(-s, best[bisect_right(ends, s)])
            ans = max(ans, cur + e)
            best.append(max(best[-1], cur))
        return ans