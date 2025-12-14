class Solution:
    def longestZigZag(self, root: Optional[TreeNode]) -> int:
        self.ans = 0

        def dfs(node):
            if not node:
                return (-1, -1)  # base: so +1 becomes 0

            left = dfs(node.left)
            right = dfs(node.right)

            left_len = left[1] + 1     # came from right, go left
            right_len = right[0] + 1   # came from left, go right

            self.ans = max(self.ans, left_len, right_len)
            return (left_len, right_len)

        dfs(root)
        return self.ans
