class Solution:
    def findSmallestSetOfVertices(self, n: int, edges: list[list[int]]) -> list[int]:
        indegree = [0] * n

        for u, v in edges:
            indegree[v] += 1

        return [i for i in range(n) if indegree[i] == 0]
