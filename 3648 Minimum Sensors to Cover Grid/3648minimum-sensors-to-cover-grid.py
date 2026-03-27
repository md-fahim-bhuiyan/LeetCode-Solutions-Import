class Solution:
    def minSensors(self, n: int, m: int, k: int) -> int:
        rows = math.ceil(n /(2*k+1))
        cols = math.ceil(m/ (2*k+1))
        return rows*cols