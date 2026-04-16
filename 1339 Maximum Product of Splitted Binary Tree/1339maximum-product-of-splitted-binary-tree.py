from typing import Optional

MOD = 1_000_000_007

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def maxProduct(self, root: Optional[TreeNode]) -> int:
        all_sums = []
        total_sum = self.treeSum(root, all_sums)
        ans = 0
        for s in all_sums:
            ans = max(ans, s * (total_sum - s))
        return ans % MOD

    def treeSum(self, root: Optional[TreeNode], all_sums: list[int]) -> int:
        if root is None:
            return 0
        left_sum = self.treeSum(root.left, all_sums)
        right_sum = self.treeSum(root.right, all_sums)
        total = root.val + left_sum + right_sum
        all_sums.append(total)
        return total