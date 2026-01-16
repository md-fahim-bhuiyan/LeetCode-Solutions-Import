class UnionFind:
    def __init__(self, n: int):
        self.id = list(range(n))
        self.rank = [0] * n

    def find(self, u: int) -> int:
        if self.id[u] != u:
            self.id[u] = self.find(self.id[u])
        return self.id[u]

    def union_by_rank(self, u: int, v: int) -> None:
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

class Solution:
    def distanceLimitedPathsExist(self, n: int, edgeList: list[list[int]], queries: list[list[int]]) -> list[bool]:
        ans = [False] * len(queries)
        uf = UnionFind(n)

        for i in range(len(queries)):
            queries[i].append(i)

        queries.sort(key=lambda x: x[2])
        edgeList.sort(key=lambda x: x[2])

        edge_idx = 0
        for p, q, limit, original_idx in queries:
            while edge_idx < len(edgeList) and edgeList[edge_idx][2] < limit:
                uf.union_by_rank(edgeList[edge_idx][0], edgeList[edge_idx][1])
                edge_idx += 1
            
            if uf.find(p) == uf.find(q):
                ans[original_idx] = True
                
        return ans