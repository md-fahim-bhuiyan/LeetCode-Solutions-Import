class Solution:
    def maximumGap(self, skill: str, station: str) -> int:
        n, m = len(skill), len(station)
        if n <= 1:
            return 0
        L = [0] * n
        ptr = 0
        for i in range(n):
            while station[ptr] != skill[i]:
                ptr += 1
            L[i] = ptr
            ptr += 1
        R = [0] * n
        ptr = m - 1
        for i in range(n - 1, -1, -1):
            while station[ptr] != skill[i]:
                ptr -= 1
            R[i] = ptr
            ptr -= 1
        return max(R[i] - L[i - 1] for i in range(1, n))