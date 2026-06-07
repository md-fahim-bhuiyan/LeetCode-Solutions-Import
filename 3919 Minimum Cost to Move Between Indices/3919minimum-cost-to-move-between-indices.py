class Solution:
    def minCost(self, nums: list[int], queries: list[list[int]]) -> list[int]:
        n = len(nums)
        c = [0] * n
        c[0], c[n - 1] = 1, n - 2
        for i in range(1, n - 1):
            if nums[i + 1] - nums[i] < nums[i] - nums[i - 1]:
                c[i] = i + 1
            else:
                c[i] = i - 1
        
        pr = [0] * n
        pl = [0] * n
        for i in range(n - 1):
            dr = 1 if c[i] == i + 1 else nums[i + 1] - nums[i]
            pr[i + 1] = pr[i] + dr
            dl = 1 if c[i + 1] == i else nums[i + 1] - nums[i]
            pl[i + 1] = pl[i] + dl
            
        res = []
        for s, e in queries:
            if s < e:
                res.append(pr[e] - pr[s])
            elif s > e:
                res.append(pl[s] - pl[e])
            else:
                res.append(0)
        return res