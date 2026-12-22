class Solution:
    def findRedundantDirectedConnection(self, edges: list[list[int]]) -> list[int]:
        n = len(edges)
        parent = [0] * (n + 1)
        candidate1 = candidate2 = None

        # Step 1: detect a node with two parents
        for u, v in edges:
            if parent[v] == 0:
                parent[v] = u
            else:
                candidate1 = [parent[v], v]
                candidate2 = [u, v]
                # Mark the second edge as invalid
                edges[edges.index([u, v])] = [0, 0]
                break

        # Step 2: union-find to detect cycle
        uf_parent = list(range(n + 1))

        def find(x):
            if uf_parent[x] != x:
                uf_parent[x] = find(uf_parent[x])
            return uf_parent[x]

        for u, v in edges:
            if u == 0 and v == 0:
                continue
            pu, pv = find(u), find(v)
            if pu == pv:
                # If a node had two parents
                if candidate1:
                    return candidate1
                return [u, v]
            uf_parent[pv] = pu

        # If no cycle found but node had two parents
        return candidate2
