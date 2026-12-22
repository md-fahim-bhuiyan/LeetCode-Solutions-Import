class Solution:
    def deleteAndEarn(self, nums: list[int]) -> int:
        bucket = [0] * 10001
        for num in nums:
            bucket[num] += num
        prev1 = 0
        prev2 = 0
        for num in bucket:
            dp = max(prev1, prev2 + num)
            prev2 = prev1
            prev1 = dp
        return prev1
