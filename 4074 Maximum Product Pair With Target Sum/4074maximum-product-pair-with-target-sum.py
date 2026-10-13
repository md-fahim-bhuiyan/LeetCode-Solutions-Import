class Solution:
    def maxProductPair(self, nums: list[int], target: int) -> list[int]:
        Z = {v: k for k, v in enumerate(nums)}
        Q = [v for v in Z if 2 * v > target and target - v in Z]
        if not Q:
            return [-1, -1]
        W = min(Q)
        return [Z[W], Z[target - W]]