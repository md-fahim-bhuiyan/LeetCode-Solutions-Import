class Solution:
    def champagneTower(self, poured: int, query_row: int, query_glass: int) -> float:
        tower = [[0.0] * 101 for _ in range(101)]
        tower[0][0] = poured
        for i in range(query_row + 1):
            for j in range(i + 1):
                if tower[i][j] > 1:
                    excess = tower[i][j] - 1
                    tower[i][j] = 1
                    tower[i + 1][j] += excess / 2
                    tower[i + 1][j + 1] += excess / 2
        return tower[query_row][query_glass]
