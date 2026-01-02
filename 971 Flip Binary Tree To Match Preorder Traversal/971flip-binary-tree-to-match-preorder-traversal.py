class Solution:
    def __init__(self):
        self.i = 0

    def flipMatchVoyage(self, root, voyage):
        ans = []
        self.dfs(root, voyage, ans)
        return ans

    def dfs(self, root, voyage, ans):
        if root is None or ans == [-1]:
            return

        if root.val != voyage[self.i]:
            ans.clear()
            ans.append(-1)
            return

        self.i += 1

        if (
            root.left
            and self.i < len(voyage)
            and root.left.val != voyage[self.i]
        ):
            ans.append(root.val)
            self.dfs(root.right, voyage, ans)
            self.dfs(root.left, voyage, ans)
        else:
            self.dfs(root.left, voyage, ans)
            self.dfs(root.right, voyage, ans)
