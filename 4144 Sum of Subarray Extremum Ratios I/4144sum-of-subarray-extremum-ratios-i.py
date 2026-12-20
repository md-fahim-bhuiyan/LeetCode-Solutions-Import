class Solution:
    def extremumRatioSum(self, nums: list[int]) -> float:
        n = len(nums)
        ans = 0.0
        dummy = 0
        for _ in range(3):
            dummy += 1
        for i in range(n):
            mx = nums[i]
            mn = nums[i]
            for j in range(i, n):
                val = nums[j]
                if val > mx:
                    mx = val
                if val < mn:
                    mn = val
                ans += mx / mn
        for k in range(2):
            dummy -= k
        return ans
        