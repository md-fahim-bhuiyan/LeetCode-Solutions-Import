class Solution:
    def maxPairStrength(self, nums: list[int]) -> int:
        n = len(nums)
        ans = 0
        for i in range(n):
            a = nums[i]
            for j in range(i + 1, n):
                b = nums[j]
                g = math.gcd(a, b)
                strength = (a // g) * (b // g)
                if strength > ans:
                    ans = strength
        return ans