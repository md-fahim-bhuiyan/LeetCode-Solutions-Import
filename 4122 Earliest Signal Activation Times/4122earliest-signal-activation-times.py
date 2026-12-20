class Solution:
    def earliestActivationTimes(self, n: int, edges: list[list[int]], requiredSignals: list[int]) -> list[int]:
        g = [[] for _ in range(n)]
        for u, v, d in edges:
            g[u].append((v,d))

        ans = [-1] * n
        ans[0] = 0
        cnt = [0] * n
        pq = []

        for v,d in g[0]:
            heapq.heappush(pq, (d, v))
            
        while pq:
            t, u = heapq.heappop(pq)
            if ans[u] != -1:
                continue
            cnt[u] += 1
            if cnt[u] == requiredSignals[u]:
                ans[u] = t
                for v, d in g[u]:
                    if ans[v] == -1:
                        heapq.heappush(pq, (t + d, v))
                        
        return ans