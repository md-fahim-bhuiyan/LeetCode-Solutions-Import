from bisect import bisect_left

class Solution:
    def minInversions(self, words: list[str], target: list[int]) -> int:
        N = len(words)
        Z = [0] * N
        for k, v in enumerate(target):
            Z[v] = k
        Q = sorted(range(N), key=words.__getitem__)
        INF = float('inf')

        def F(lo, hi, d):
            CT = 0
            T = None
            if len(words[Q[lo]]) == d:
                T = Z[Q[lo]]
                lo += 1
            H = []
            i = lo
            while i < hi:
                ch = words[Q[i]][d]
                j = i + 1
                while j < hi and words[Q[j]][d] == ch:
                    j += 1
                S, c = F(i, j, d + 1)
                H.append(S)
                CT += c
                i = j

            if T is not None:
                CT += sum(bisect_left(S, T) for S in H)

            m = len(H)
            if m > 1:
                W = [[0] * m for _ in range(m)]
                for i in range(m):
                    for j in range(i + 1, m):
                        a, b = H[i], H[j]
                        if len(a) <= len(b):
                            x = sum(bisect_left(b, v) for v in a)
                        else:
                            x = sum(len(a) - bisect_left(a, u) for u in b)
                        W[i][j] = x
                        W[j][i] = len(a) * len(b) - x

                R = []
                for c in range(m):
                    r = [0]
                    for i in range(m):
                        w = W[i][c]
                        r += [y + w for y in r]
                    R.append(r)

                FM = (1 << m) - 1
                B = [INF] * (FM + 1)
                B[0] = 0
                for s in range(FM):
                    b = B[s]
                    rem = FM ^ s
                    while rem:
                        low = rem & -rem
                        c = low.bit_length() - 1
                        t = b + R[c][s]
                        u = s | low
                        if t < B[u]:
                            B[u] = t
                        rem ^= low
                CT += B[FM]

            M = [] if T is None else [T]
            for S in H:
                M += S
            M.sort()
            return M, CT

        return F(0, N, 0)[1]