class Solution:
    def minTime(self, n: int, edges: List[List[int]], k: int) -> int:
        edges.sort(key=lambda x: x[2])

        parent = list(range(n))
        rank = [0] * n

        arr = sorted({0, *[w for *_, w in edges]}, reverse=True)

        # print(f"arr: {arr}")

        def find(x: int) -> int:
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        i = len(edges) - 1
        count = n

        ans = 0
        for w in arr:
            while i >= 0 and edges[i][2] > w:
                u, v, _ = edges[i]
                a, b = find(u), find(v)
                if a != b:
                    if rank[a] < rank[b]:
                        a, b = b, a
                    parent[b] = a
                    if rank[a] == rank[b]:
                        rank[a] += 1
                    # print(f" union {u} and  {v}. time: {w}")
                    count -= 1
                i -= 1

            # print(f"w: {w}, count: {count}, i: {i}")
            if count >= k:
                ans = w

        return ans