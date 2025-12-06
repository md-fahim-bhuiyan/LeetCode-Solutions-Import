class Solution:
    def sumEvenGrandparent(self, root):
        return self.dfs(root, None, None)

    def dfs(self, node, parent, grandparent):
        if not node:
            return 0

        total = 0
        if grandparent is not None and grandparent.val % 2 == 0:
            total += node.val

        total += self.dfs(node.left, node, parent)
        total += self.dfs(node.right, node, parent)

        return total
