class Solution:
    def minDiffInBST(self, root: TreeNode) -> int:
        stack = []
        prev = None
        min_diff = float('inf')
        node = root

        while stack or node:
            while node:
                stack.append(node)
                node = node.left
            node = stack.pop()
            if prev is not None:
                min_diff = min(min_diff, node.val - prev)
            prev = node.val
            node = node.right

        return min_diff
