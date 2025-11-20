class Solution:
    def minTime(self, n: int, edges: List[List[int]]) -> int:
        g = [[] for _ in range(n)]
        for u, v, s, e in edges:
            g[u].append((v, s, e))

        dis = [inf] * n
        dis[0] = 0
        pq = [(0, 0)]
        while pq:
            mind, u = heappop(pq)
            if mind > dis[u]:
                continue
            for v, s, e in g[u]:
                if mind <= e:
                    if (tmp := max(s, mind) + 1) < dis[v]:
                        dis[v] = tmp
                        heappush(pq, (tmp, v))
        return dis[n-1] if dis[n-1] < inf else -1