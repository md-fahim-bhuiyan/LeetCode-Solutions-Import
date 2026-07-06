from typing import List

class Solution:
    def maxValidPairSum(self, nums: List[int], k: int) -> int:
        n = len(nums)
        suffix = [0] * n
        suffix[-1] = nums[-1]

        for i in range(n - 2, -1, -1):
            suffix[i] = max(nums[i], suffix[i + 1])

        answer = float('-inf')

        for i in range(n - k):
            answer = max(answer, nums[i] + suffix[i + k])

        return answer