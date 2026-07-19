class Solution:
    def countDominantNodes(self, root: TreeNode | None) -> int:
        a = 0
        def f(x):
            nonlocal a
            if not x:
                return float('-inf')
            y = f(x.left)
            z = f(x.right)
            if x.val >= y and x.val >= z:
                a += 1
            return max(x.val, y, z)
        f(root)
        return a