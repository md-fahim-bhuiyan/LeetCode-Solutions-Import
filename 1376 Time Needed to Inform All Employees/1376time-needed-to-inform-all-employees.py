from collections import defaultdict

class Solution:
    def numOfMinutes(self, n, headID, manager, informTime):
        tree = defaultdict(list)

        for i in range(n):
            if manager[i] != -1:
                tree[manager[i]].append(i)

        def dfs(u):
            max_time = 0
            for v in tree[u]:
                max_time = max(max_time, dfs(v))
            return informTime[u] + max_time

        return dfs(headID)
