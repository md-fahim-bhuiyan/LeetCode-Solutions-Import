class Solution:
    def shortestSuperstring(self, words: list[str]) -> str:
        n = len(words)
        cost = [[0]*n for _ in range(n)]

        def getCost(a,b):
            l = min(len(a), len(b))
            for k in range(l,0,-1):
                if a[-k:] == b[:k]:
                    return len(b)-k
            return len(b)

        for i in range(n):
            for j in range(n):
                if i != j:
                    cost[i][j] = getCost(words[i], words[j])

        dp = [[float('inf')]*n for _ in range(1<<n)]
        parent = [[-1]*n for _ in range(1<<n)]

        for i in range(n):
            dp[1<<i][i] = len(words[i])

        for mask in range(1<<n):
            for j in range(n):
                if not (mask & (1<<j)):
                    continue
                prev_mask = mask ^ (1<<j)
                if prev_mask == 0:
                    continue
                for i in range(n):
                    if prev_mask & (1<<i):
                        val = dp[prev_mask][i] + cost[i][j]
                        if val < dp[mask][j]:
                            dp[mask][j] = val
                            parent[mask][j] = i

        # reconstruct path
        mask = (1<<n)-1
        j = min(range(n), key=lambda x: dp[mask][x])
        path = []
        while j != -1:
            path.append(j)
            j, mask = parent[mask][j], mask ^ (1<<path[-1])
        path = path[::-1]

        ans = words[path[0]]
        for k in range(1,n):
            i,j = path[k-1], path[k]
            ans += words[j][len(words[j])-cost[i][j]:]
        return ans
