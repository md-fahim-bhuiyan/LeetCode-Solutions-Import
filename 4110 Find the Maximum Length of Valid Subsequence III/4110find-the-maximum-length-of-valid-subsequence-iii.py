class Solution:
    def maximumLength(self, nums: list[int], k: int) -> int:
        dp = [0] * k
        answer = 0

        for num in nums:
            remainder = num % k
            length = dp[(-remainder) % k] + 1
            dp[remainder] = length
            if length > answer:
                answer = length

        return answer