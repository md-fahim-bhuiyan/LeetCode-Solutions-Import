from typing import List

class FenwickTree:
    def __init__(self, n: int):
        # BIT is 1-indexed
        self.sums = [0] * (n + 1)

    def add(self, i: int, delta: int):
        while i < len(self.sums):
            self.sums[i] += delta
            i += i & -i  # lowbit

    def get(self, i: int) -> int:
        total = 0
        while i > 0:
            total += self.sums[i]
            i -= i & -i  # lowbit
        return total


class Solution:
    def reversePairs(self, nums: List[int]) -> int:
        ans = 0
        ranks = self.getRanks(nums)
        tree = FenwickTree(len(ranks))

        # iterate from right to left
        for num in reversed(nums):
            ans += tree.get(ranks[num] - 1)
            tree.add(ranks[num * 2], 1)

        return ans

    def getRanks(self, nums: List[int]) -> dict:
        # Get unique sorted values including num * 2
        sorted_set = set(nums)
        for num in nums:
            sorted_set.add(num * 2)
        sorted_list = sorted(sorted_set)
        
        # Assign ranks starting from 1
        return {num: i + 1 for i, num in enumerate(sorted_list)}
