class Solution:
    def minArraySum(self, nums: list[int]) -> int:

        mx = 10**5
        pres = [False] * (mx + 1)
        for x in nums:
            pres[x] = True
        best = [float('inf')] * (mx + 1)
        for d in range(1, mx + 1):
            if pres[d]:
                for m in range(d, mx + 1, d):
                    if best[m] > d:
                        best[m] = d
        res = 0
        for x in nums:
            res += best[x]
        return res