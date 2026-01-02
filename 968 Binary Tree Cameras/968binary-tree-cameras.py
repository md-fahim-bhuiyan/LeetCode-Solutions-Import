class Solution:
    def minCameraCover(self, root):
        ans = self.dfs(root)
        return min(ans[1], ans[2])

    def dfs(self, root):
        if root is None:
            return [0, 0, 1000]

        l = self.dfs(root.left)
        r = self.dfs(root.right)

        s0 = l[1] + r[1]

        s1 = min(
            l[2] + min(r[1], r[2]),
            r[2] + min(l[1], l[2])
        )

        s2 = min(l[0], l[1], l[2]) + min(r[0], r[1], r[2]) + 1

        return [s0, s1, s2]
