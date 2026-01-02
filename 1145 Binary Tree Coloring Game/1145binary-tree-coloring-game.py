class Solution:
    def btreeGameWinningMove(self, root, n, x):
        self.leftCount = 0
        self.rightCount = 0

        def count(node):
            if not node:
                return 0
            l = count(node.left)
            r = count(node.right)
            if node.val == x:
                self.leftCount = l
                self.rightCount = r
            return 1 + l + r

        count(root)
        return max(self.leftCount, self.rightCount, n - self.leftCount - self.rightCount - 1) > n // 2
