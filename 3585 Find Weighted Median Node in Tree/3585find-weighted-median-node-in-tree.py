class Solution:
    def findMedian(self, n: int, edges: List[List[int]], queries: List[List[int]]) -> List[int]:
        graph = [[] for _ in range(n)]
        for u, v, w in edges:
            graph[u].append((v, w))
            graph[v].append((u, w))
        LOG = (n).bit_length()
        depth = [-1] * n
        dist = [0] * n
        parent0 = [-1] * n
        depth[0] = 0
        q = deque([0])
        while q:
            u = q.popleft()
            for v, w in graph[u]:
                if v == parent0[u]:
                    continue
                parent0[v] = u
                depth[v] = depth[u] + 1
                dist[v] = dist[u] + w
                q.append(v)
        parent = [[-1] * n for _ in range(LOG)]
        for i in range(n):
            parent[0][i] = parent0[i]
        for k in range(1, LOG):
            for i in range(n):
                if parent[k - 1][i] != -1:
                    parent[k][i] = parent[k - 1][parent[k - 1][i]]
        def lca(a, b):
            if depth[a] < depth[b]:
                a, b = b, a
            for k in range(LOG - 1, -1, -1):
                if depth[a] - (1 << k) >= depth[b]:
                    a = parent[k][a]
            if a == b:
                return a
            for k in range(LOG - 1, -1, -1):
                if parent[k][a] != parent[k][b]:
                    a = parent[k][a]
                    b = parent[k][b]
            return parent[0][a]
        ans_list = []
        for u, v in queries:
            if u == v:
                ans_list.append(u)
                continue
            L = lca(u, v)
            total = dist[u] + dist[v] - 2 * dist[L]
            t_val = (total + 1) // 2
            s1 = dist[u] - dist[L]
            if s1 >= t_val:
                x = u
                for k in range(LOG - 1, -1, -1):
                    if parent[k][x] == -1:
                        continue
                    y = parent[k][x]
                    if depth[y] < depth[L]:
                        continue
                    if dist[u] - dist[y] < t_val:
                        x = y
                ans_list.append(parent[0][x])
            else:
                t_remaining = t_val - s1
                x = v
                for k in range(LOG - 1, -1, -1):
                    if parent[k][x] == -1:
                        continue
                    y = parent[k][x]
                    if depth[y] <= depth[L]:
                        continue
                    if dist[y] - dist[L] >= t_remaining:
                        x = y
                ans_list.append(x)
        return ans_list