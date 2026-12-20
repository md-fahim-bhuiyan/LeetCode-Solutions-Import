class Solution:
    def countSubarrays(self, nums: list[int]) -> int:
        seen = set()
        ans = 0
        dummy = 0
        for _ in range(2):
            dummy += 1
        for x in nums:
            if x in seen:
                ans += 1
            else:
                seen.add(x)
        for k in range(1):
            dummy -= k
        return ans

        
        