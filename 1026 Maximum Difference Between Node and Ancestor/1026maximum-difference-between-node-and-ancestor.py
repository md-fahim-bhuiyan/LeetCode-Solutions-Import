class Solution:
    def maxAncestorDiff(self, root: TreeNode) -> int:
        def dfs(node, mn, mx):
            if not node:
                return 0
            mn = min(mn, node.val)
            mx = max(mx, node.val)
            left = dfs(node.left, mn, mx)
            right = dfs(node.right, mn, mx)
            return max(mx - mn, left, right)
        
        return dfs(root, root.val, root.val)