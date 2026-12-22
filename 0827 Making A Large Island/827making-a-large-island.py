class Solution:
    def largestIsland(self, grid: list[list[int]]) -> int:
        m, n = len(grid), len(grid[0])
        sizes = [0, 0]

        def paint(i, j, id_):
            if i < 0 or i >= m or j < 0 or j >= n or grid[i][j] != 1:
                return 0
            grid[i][j] = id_
            return 1 + paint(i + 1, j, id_) + paint(i - 1, j, id_) + paint(i, j + 1, id_) + paint(i, j - 1, id_)

        def get_id(i, j):
            return grid[i][j] if 0 <= i < m and 0 <= j < n else 0

        def get_size(neighbor_ids):
            return sum(sizes[i] for i in neighbor_ids)

        for i in range(m):
            for j in range(n):
                if grid[i][j] == 1:
                    sizes.append(paint(i, j, len(sizes)))

        max_size = 0
        for i in range(m):
            for j in range(n):
                if grid[i][j] == 0:
                    neighbor_ids = {
                        get_id(i - 1, j), get_id(i + 1, j),
                        get_id(i, j - 1), get_id(i, j + 1)
                    }
                    max_size = max(max_size, 1 + get_size(neighbor_ids))

        return m * n if max_size == 0 else max_size
