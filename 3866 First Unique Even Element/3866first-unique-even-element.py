from collections import Counter


class Solution:
    def firstUniqueEven(self, nums: list[int]) -> int:
        cnt = Counter(nums)
        for num in nums:
            if cnt[num] == 1 and num % 2 == 0:
                return num
        return -1