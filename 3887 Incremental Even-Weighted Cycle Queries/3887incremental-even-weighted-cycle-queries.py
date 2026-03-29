class Solution:
    def numberOfEdgesAdded(self, n: int, edges: List[List[int]]) -> int:
        parent = list(range(n))
        weight = [0] * n

        def find(i):
            if parent[i] != i:
                orig_parent = parent[i]
                parent[i] = find(parent[i])
                weight[i] = (weight[i] + weight[orig_parent]) % 2
            return parent[i]

        ans = 0
        for u, v, w in edges:
            root_u = find(u)
            root_v = find(v)

            if root_u == root_v:
                if (weight[u] + weight[v]) % 2 == w:
                    ans += 1
            else:
                parent[root_u] = root_v
                weight[root_u] = (w + weight[u] + weight[v]) % 2
                ans += 1

        return ans