from collections import deque
from typing import List

class Solution:
    def maxPartitionFactor(self, points: List[List[int]]) -> int:
        n = len(points)
        if n == 2:
            return 0
        mx = 0
        for i in range(n):
            xi, yi = points[i]
            for j in range(i + 1, n):
                xj, yj = points[j]
                d = abs(xi - xj) + abs(yi - yj)
                if d > mx:
                    mx = d
        def ok(T: int) -> bool:
            adj = [[] for _ in range(n)]
            for i in range(n):
                xi, yi = points[i]
                for j in range(i + 1, n):
                    xj, yj = points[j]
                    if abs(xi - xj) + abs(yi - yj) < T:
                        adj[i].append(j)
                        adj[j].append(i)
            color = [-1] * n
            for s in range(n):
                if color[s] != -1:
                    continue
                color[s] = 0
                q = deque([s])
                while q:
                    u = q.popleft()
                    cu = color[u]
                    for v in adj[u]:
                        if color[v] == -1:
                            color[v] = cu ^ 1
                            q.append(v)
                        elif color[v] == cu:
                            return False
            return True
        lo, hi = 0, mx + 1
        while lo < hi:
            mid = (lo + hi + 1) // 2
            if ok(mid):
                lo = mid
            else:
                hi = mid - 1
        return lo