class Solution:
    def palindromePath(self, n: int, edges: list[list[int]], s: str, queries: list[str]) -> list[bool]:
        # Build adjacency list efficiently
        adj = [[] for _ in range(n)]
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)
            
        parent = [-1] * n
        depth = [0] * n
        sz = [1] * n
        heavy = [-1] * n
        
        # Iterative BFS/DFS order generation to prevent memory explosion
        order = []
        stack = [0]
        parent[0] = -1
        
        while stack:
            u = stack.pop()
            order.append(u)
            for v in adj[u]:
                if v != parent[u]:
                    parent[v] = u
                    depth[v] = depth[u] + 1
                    stack.append(v)
                    
        # Compute subtree sizes and heavy children in reverse order
        for u in reversed(order):
            p = parent[u]
            if p != -1:
                sz[p] += sz[u]
                if heavy[p] == -1 or sz[u] > sz[heavy[p]]:
                    heavy[p] = u
                        
        head = list(range(n))
        pos = [0] * n
        cur_pos = 0
        
        # HLD chain positioning
        stack = [0]
        while stack:
            u = stack.pop()
            pos[u] = cur_pos
            cur_pos += 1
            
            hv = heavy[u]
            # Push non-heavy children first so heavy child is popped last (processed first)
            for v in adj[u]:
                if v != parent[u] and v != hv:
                    head[v] = v
                    stack.append(v)
            if hv != -1:
                head[hv] = head[u]
                stack.append(hv)
                
        # Fenwick tree (Binary Indexed Tree) for range XOR queries
        bit = [0] * (n + 1)
        
        def update_bit(idx, val):
            idx += 1
            while idx <= n:
                bit[idx] ^= val
                idx += idx & (-idx)
                
        def query_bit(idx):
            idx += 1
            res = 0
            while idx > 0:
                res ^= bit[idx]
                idx -= idx & (-idx)
            return res
            
        def range_query(l, r):
            return query_bit(r) ^ query_bit(l - 1)
            
        # Initialize BIT with character masks
        masks = [1 << (ord(ch) - ord('a')) for ch in s]
        for i in range(n):
            update_bit(pos[i], masks[i])

        def query_path(u, v):
            res = 0
            while head[u] != head[v]:
                if depth[head[u]] < depth[head[v]]:
                    u, v = v, u
                res ^= range_query(pos[head[u]], pos[u])
                u = parent[head[u]]
            if depth[u] > depth[v]:
                u, v = v, u
            res ^= range_query(pos[u], pos[v])
            return res

        ans = []
        for q in queries:
            parts = q.split()
            if parts[0] == "update":
                u = int(parts[1])
                c = parts[2]
                new_mask = 1 << (ord(c) - ord('a'))
                if masks[u] != new_mask:
                    update_bit(pos[u], masks[u] ^ new_mask)
                    masks[u] = new_mask
            else:
                u = int(parts[1])
                v = int(parts[2])
                mask = query_path(u, v)
                ans.append(mask == 0 or (mask & (mask - 1)) == 0)
                
        return ans