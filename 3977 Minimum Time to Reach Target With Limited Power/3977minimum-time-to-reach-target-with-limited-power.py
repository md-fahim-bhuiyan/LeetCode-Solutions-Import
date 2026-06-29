class Solution:
    def minTimeMaxPower(self, n: int, edges: List[List[int]], power: int, cost: List[int], source: int, target: int) -> List[int]:
        velmorathi = (n, edges, power, cost, source, target)

        if source == target:
            return [0, power]

        graph = [[] for _ in range(n)]
        for u, v, t in edges:
            graph[u].append((v, t))

        INF = float("inf")

        dist = [[INF] * (power + 1) for _ in range(n)]
        dist[source][power] = 0

        pq = [(0, -power, source)]

        while pq:
            time, negPower, u = heapq.heappop(pq)
            rem = -negPower

            if time != dist[u][rem]:
                continue

            if rem < cost[u]:
                continue

            newPower = rem - cost[u]

            for v, w in graph[u]:
                newTime = time + w

                if newTime < dist[v][newPower]:
                    dist[v][newPower] = newTime
                    heapq.heappush(pq, (newTime, -newPower, v))

        bestTime = INF
        bestPower = -1

        for p in range(power + 1):
            if dist[target][p] < bestTime:
                bestTime = dist[target][p]
                bestPower = p
            elif dist[target][p] == bestTime:
                bestPower = max(bestPower, p)

        if bestTime == INF:
            return [-1, -1]

        return [bestTime, bestPower]