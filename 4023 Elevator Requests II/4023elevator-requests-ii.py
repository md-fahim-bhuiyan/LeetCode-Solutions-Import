class Solution(object):
    def elevatorRequests(self, n, start, requests):
        left = sorted(start - x for x in requests if x < start)
        right = sorted(x - start for x in requests if x > start)
        p, q = len(left), len(right)
        total = p + q
        if total == 0:
            return 0

        INF = float('inf')
        dpL = [[INF] * (q + 1) for _ in range(p + 1)]
        dpR = [[INF] * (q + 1) for _ in range(p + 1)]
        dpL[0][0] = 0
        dpR[0][0] = 0

        for i in range(p + 1):
            for j in range(q + 1):
                if i == 0 and j == 0:
                    continue
                R = total - (i + j) + 1
                if i >= 1:
                    best = INF
                    d = left[i - 1] - (left[i - 2] if i >= 2 else 0)
                    if dpL[i - 1][j] < INF:
                        best = min(best, dpL[i - 1][j] + d * R)
                    d2 = (right[j - 1] if j >= 1 else 0) + left[i - 1]
                    if dpR[i - 1][j] < INF:
                        best = min(best, dpR[i - 1][j] + d2 * R)
                    dpL[i][j] = best
                if j >= 1:
                    best2 = INF
                    d = right[j - 1] - (right[j - 2] if j >= 2 else 0)
                    if dpR[i][j - 1] < INF:
                        best2 = min(best2, dpR[i][j - 1] + d * R)
                    d2 = (left[i - 1] if i >= 1 else 0) + right[j - 1]
                    if dpL[i][j - 1] < INF:
                        best2 = min(best2, dpL[i][j - 1] + d2 * R)
                    dpR[i][j] = best2

        return min(dpL[p][q], dpR[p][q])