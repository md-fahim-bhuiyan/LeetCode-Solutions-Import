from collections import defaultdict
from typing import List

class UnionFind:
    def __init__(self, n: int):
        self.id = list(range(n))
        self.rank = [0] * n

    def unionByRank(self, u: int, v: int):
        i = self.find(u)
        j = self.find(v)
        if i == j:
            return
        if self.rank[i] < self.rank[j]:
            self.id[i] = j
        elif self.rank[i] > self.rank[j]:
            self.id[j] = i
        else:
            self.id[i] = j
            self.rank[j] += 1

    def find(self, u: int) -> int:
        if self.id[u] != u:
            self.id[u] = self.find(self.id[u])
        return self.id[u]

class Solution:
    def numberOfGoodPaths(self, vals: List[int], edges: List[List[int]]) -> int:
        n = len(vals)
        ans = n
        uf = UnionFind(n)
        tree = [[] for _ in range(n)]
        valToNodes = defaultdict(list)

        for i, val in enumerate(vals):
            valToNodes[val].append(i)

        for u, v in edges:
            if vals[v] <= vals[u]:
                tree[u].append(v)
            if vals[u] <= vals[v]:
                tree[v].append(u)

        for val in sorted(valToNodes):
            nodes = valToNodes[val]
            for u in nodes:
                for v in tree[u]:
                    uf.unionByRank(u, v)
            rootCount = defaultdict(int)
            for u in nodes:
                rootCount[uf.find(u)] += 1
            for count in rootCount.values():
                ans += count * (count - 1) // 2

        return ans