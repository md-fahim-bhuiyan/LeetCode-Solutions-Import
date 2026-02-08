from collections import deque, defaultdict

class UnionFind:
    def __init__(self, n):
        self.id = list(range(n))
        self.rank = [0] * n

    def unionByRank(self, u, v):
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

    def find(self, u):
        if self.id[u] != u:
            self.id[u] = self.find(self.id[u])
        return self.id[u]

class Solution:
    def magnificentSets(self, n, edges):
        graph = [[] for _ in range(n)]
        uf = UnionFind(n)
        rootToGroupSize = defaultdict(int)

        for edge in edges:
            u, v = edge[0] - 1, edge[1] - 1
            graph[u].append(v)
            graph[v].append(u)
            uf.unionByRank(u, v)

        for i in range(n):
            newGroupSize = self.bfs(graph, i)
            if newGroupSize == -1:
                return -1
            root = uf.find(i)
            rootToGroupSize[root] = max(rootToGroupSize[root], newGroupSize)

        ans = sum(rootToGroupSize.values())
        return ans

    def bfs(self, graph, u):
        step = 0
        q = deque([u])
        nodeToStep = {u: 1}

        while q:
            step += 1
            for _ in range(len(q)):
                u = q.popleft()
                for v in graph[u]:
                    if v not in nodeToStep:
                        q.append(v)
                        nodeToStep[v] = step + 1
                    elif nodeToStep[v] == step:
                        # There is an odd number of edges in the cycle.
                        return -1

        return step