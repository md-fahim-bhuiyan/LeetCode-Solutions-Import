class Solution:
    def maxActivated(self, points: list[list[int]]) -> int:
        if not points:
            return 1

        class DSU:
            def __init__(self, n: int):
                self.parent = list(range(n))
                self.size = [1] * n

            def find(self, x: int) -> int:
                while self.parent[x] != x:
                    self.parent[x] = self.parent[self.parent[x]]
                    x = self.parent[x]
                return x

            def union(self, a: int, b: int) -> None:
                ra, rb = self.find(a), self.find(b)
                if ra == rb:
                    return
                if self.size[ra] < self.size[rb]:
                    ra, rb = rb, ra
                self.parent[rb] = ra
                self.size[ra] += self.size[rb]

        x_id = {}
        y_id = {}

        for x, y in points:
            if x not in x_id:
                x_id[x] = len(x_id)
            if y not in y_id:
                y_id[y] = len(y_id)

        x_cnt = len(x_id)
        dsu = DSU(x_cnt + len(y_id))

        for x, y in points:
            dsu.union(x_id[x], x_cnt + y_id[y])

        comp_size = {}
        for x, y in points:
            root = dsu.find(x_id[x])
            comp_size[root] = comp_size.get(root, 0) + 1

        first = second = 0
        for sz in comp_size.values():
            if sz > first:
                second = first
                first = sz
            elif sz > second:
                second = sz

        return first + second + 1