class Solution:
    def maximumValue(self, n, s, m):
        k = n // 2
        return s if k == 0 else s + k * m - (k - 1)