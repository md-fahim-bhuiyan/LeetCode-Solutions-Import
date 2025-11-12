class UnionFind:
    def __init__(self, n: int):
        self.count = n
        self.id = list(range(n))
        self.rank = [0] * n

    def find(self, u: int) -> int:
        if self.id[u] != u:
            self.id[u] = self.find(self.id[u])
        return self.id[u]

    def union(self, u: int, v: int):
        i, j = self.find(u), self.find(v)
        if i == j:
            return
        if self.rank[i] < self.rank[j]:
            self.id[i] = j
        elif self.rank[i] > self.rank[j]:
            self.id[j] = i
        else:
            self.id[i] = j
            self.rank[j] += 1
        self.count -= 1


class Solution:
    def minSwapsCouples(self, row: list[int]) -> int:
        n = len(row) // 2
        uf = UnionFind(n)
        for i in range(n):
            uf.union(row[2*i] // 2, row[2*i+1] // 2)
        return n - uf.count
