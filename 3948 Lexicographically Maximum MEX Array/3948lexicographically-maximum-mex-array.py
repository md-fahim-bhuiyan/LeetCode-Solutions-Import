class Solution:
    def maximumMEX(self, nums: List[int]) -> List[int]:
        n = len(nums)
        suf = [0] * n
        vis = [False] * (n + 2)
        m = 0
        for i in range(n - 1, -1, -1):
            if nums[i] <= n:
                vis[nums[i]] = True
            while vis[m]:
                m += 1
            suf[i] = m
            
        ans = []
        i = 0
        while i < n:
            t = suf[i]
            ans.append(t)
            if t == 0:
                ans.extend([0] * (n - 1 - i))
                break
            
            req = t
            v2 = [False] * t
            while req > 0:
                v = nums[i]
                if v < t and not v2[v]:
                    v2[v] = True
                    req -= 1
                i += 1
                
        return ans