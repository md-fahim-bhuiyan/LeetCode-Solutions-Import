class Solution:
    def minCost(self, nums: list[int]) -> int:
        n = len(nums)
        ans = nums[0] + nums[-1]

        ns = 0
        nc = 0
        mx_n = -10**18
        mn_p = 10**18

        for i in range(1,n-1):
            x = nums[i]
            if x < 0:
                ns += x
                nc += 1
                if x > mx_n:
                    mx_n = x
            else:
                if x < mn_p:
                    mn_p = x
                    
        if nc % 2 == 0:
            ans += ns
        else:
            p1 = -mx_n
            p2 = mn_p
            ans += ns + (p1 if p1 < p2 else p2)
            
        return ans