# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def printTree(self, root: TreeNode) -> list[list[str]]:
        def getHeight(node):
            if not node:
                return -1
            return 1 + max(getHeight(node.left), getHeight(node.right))
        
        def fill(res, node, r, c, h):
            if not node:
                return
            res[r][c] = str(node.val)
            offset = 2**(h - r - 1)
            fill(res, node.left, r + 1, c - offset, h)
            fill(res, node.right, r + 1, c + offset, h)
        
        h = getHeight(root)
        m, n = h + 1, 2**(h + 1) - 1
        res = [[""] * n for _ in range(m)]
        fill(res, root, 0, (n - 1)//2, h)
        return res
