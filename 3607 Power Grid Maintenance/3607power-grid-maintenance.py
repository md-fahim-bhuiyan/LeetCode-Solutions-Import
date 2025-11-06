from collections import defaultdict
from sortedcontainers import SortedList

class DSU:
    def __init__(self, n):
        self.parent = list(range(n + 1))
        self.rank = [0] * (n + 1)

    def find(self, x):
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, x, y):
        rx, ry = self.find(x), self.find(y)
        if rx == ry:
            return
        if self.rank[rx] < self.rank[ry]:
            self.parent[rx] = ry
        elif self.rank[rx] > self.rank[ry]:
            self.parent[ry] = rx
        else:
            self.parent[ry] = rx
            self.rank[rx] += 1


class Solution:
    def processQueries(self, c: int, connections: list[list[int]], queries: list[list[int]]) -> list[int]:
        dsu = DSU(c)

        # Step 1: Build connected components
        for u, v in connections:
            dsu.union(u, v)

        # Step 2: Group nodes by component root
        groups = defaultdict(list)
        for i in range(1, c + 1):
            root = dsu.find(i)
            groups[root].append(i)

        # Step 3: Initialize online stations list
        online = {}
        for root, members in groups.items():
            online[root] = SortedList(members)

        # Step 4: Track offline status
        is_offline = [False] * (c + 1)

        res = []
        for t, x in queries:
            root = dsu.find(x)
            if t == 2:
                if not is_offline[x]:
                    is_offline[x] = True
                    online[root].discard(x)
            else:  # [1, x]
                if not is_offline[x]:
                    res.append(x)
                else:
                    if online[root]:
                        res.append(online[root][0])
                    else:
                        res.append(-1)
        return res
