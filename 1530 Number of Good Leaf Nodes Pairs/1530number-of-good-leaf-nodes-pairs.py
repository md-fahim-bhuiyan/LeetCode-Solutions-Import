class Solution:
    def countPairs(self, root, distance):
        self.ans = 0
        self.dfs(root, distance)
        return self.ans

    def dfs(self, root, distance):
        d = [0] * (distance + 1)

        if root is None:
            return d

        if root.left is None and root.right is None:
            d[0] = 1
            return d

        dl = self.dfs(root.left, distance)
        dr = self.dfs(root.right, distance)

        for i in range(distance):
            for j in range(distance):
                if i + j + 2 <= distance:
                    self.ans += dl[i] * dr[j]

        for i in range(distance):
            d[i + 1] = dl[i] + dr[i]

        return d
