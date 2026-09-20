class Solution:
    def cyclicShift(self, n: int, grid: list[list[int]], rowShift: list[int], colShift: list[int]) -> list[list[int]]:
        return [
            [
                grid[(r + colShift[c]) % n][(c + rowShift[(r + colShift[c]) % n]) % n]
                for c in range(n)
            ]
            for r in range(n)
        ]