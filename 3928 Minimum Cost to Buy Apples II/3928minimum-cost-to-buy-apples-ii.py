import heapq 
class Solution:
    def minCost(self, n: int, prices: List[int], roads: List[List[int]]) -> List[int]:
        g1 = [[] for _ in range(n)]
        g2 = [[] for _ in range(n)]
        for u, v, cost, tax in roads:
            g1[u].append((v, cost))
            g1[v].append((u, cost))
            g2[u].append((v, cost * tax))
            g2[v].append((u, cost * tax))
            
        def get_dists(start, graph):
            dists = [float('inf')] * n
            dists[start] = 0
            pq = [(0, start)]
            while pq:
                d, u = heapq.heappop(pq)
                if d > dists[u]:
                    continue
                for v, w in graph[u]:
                    if dists[v] > d + w:
                        dists[v] = d + w
                        heapq.heappush(pq, (dists[v], v))
            return dists
        ans = []
        for i in range(n):
            d1 = get_dists(i, g1)
            d2 = get_dists(i, g2)
            ans.append(min(d1[j] + d2[j] + prices[j] for j in range(n)))
        return ans