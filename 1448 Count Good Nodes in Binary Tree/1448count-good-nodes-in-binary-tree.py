class Solution:
    def goodNodes(self, root: TreeNode, mx: int = float("-inf")) -> int:
        if not root:
            return 0
        new_max = max(mx, root.val)
        return (1 if root.val >= mx else 0) + \
               self.goodNodes(root.left, new_max) + \
               self.goodNodes(root.right, new_max)