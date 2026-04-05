class Solution:
    def minOperations(self, nums: list[int], k: int) -> int:
        n = len(nums)
        if k > n // 2: return -1
        if k == 0: return 0
        
        C = [0] * n
        for i in range(n):
            prev = nums[i-1] if i > 0 else nums[n-1]
            nxt = nums[i+1] if i < n-1 else nums[0]
            target = prev if prev > nxt else nxt
            target += 1
            C[i] = target - nums[i] if target > nums[i] else 0
            
        def solve_linear(arr, k_req):
            if k_req == 0: return 0
            if k_req * 2 - 1 > len(arr): return float('inf')
            
            dp0 = [float('inf')] * (k_req + 1)
            dp1 = [float('inf')] * (k_req + 1)
            dp0[0] = 0
            
            for i, val in enumerate(arr):
                for j in range(min(k_req, (i + 2) // 2), 0, -1):
                    next_dp1 = dp0[j-1] + val
                    if dp1[j] < dp0[j]:
                        dp0[j] = dp1[j]
                    dp1[j] = next_dp1
            return dp0[k_req] if dp0[k_req] < dp1[k_req] else dp1[k_req]

        ans1 = solve_linear(C[:-1], k)
        ans2 = C[-1] + solve_linear(C[1:-2], k - 1)
        return ans1 if ans1 < ans2 else ans2