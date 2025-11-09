import heapq
class Solution:
    def findCheapestPrice(self, n: int, flights: list[list[int]], src: int, dst: int, k: int) -> int:
        graph = [[] for _ in range(n)]
        for u, v, w in flights:
            graph[u].append((v, w))
        heap = [(0, src, 0)]
        dist = {}
        while heap:
            cost, u, stops = heapq.heappop(heap)
            if u == dst:
                return cost
            if stops > k or (u, stops) in dist and dist[(u, stops)] <= cost:
                continue
            dist[(u, stops)] = cost
            for v, w in graph[u]:
                heapq.heappush(heap, (cost + w, v, stops + 1))
        return -1
