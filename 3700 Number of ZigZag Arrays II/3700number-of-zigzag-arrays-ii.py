MOD = 10**9 + 7

class Solution:
    def zigZagArrays(self, n: int, l: int, r: int) -> int:
        m = r - l + 1
        if n == 1:
            return m
        if n == 2:
            return m * (m - 1) % MOD
        size = 2 * m
        T = [[0] * size for _ in range(size)]
        for y in range(m):
            for x in range(m):
                if x < y:
                    T[m + x][y] = 1
                if x > y:
                    T[x][m + y] = 1
        vec = [0] * size
        for x in range(m):
            for y in range(m):
                if x < y:
                    vec[y] = (vec[y] + 1) % MOD
                if x > y:
                    vec[m + y] = (vec[m + y] + 1) % MOD
        def matmul(A, B):
            n = len(A)
            C = [[0] * n for _ in range(n)]
            for i in range(n):
                for k in range(n):
                    if A[i][k]:
                        for j in range(n):
                            C[i][j] = (C[i][j] + A[i][k] * B[k][j]) % MOD
            return C
        def matpow(M, e):
            n = len(M)
            res = [[1 if i == j else 0 for j in range(n)] for i in range(n)]
            while e:
                if e & 1:
                    res = matmul(res, M)
                M = matmul(M, M)
                e //= 2
            return res
        def matvec(M, v):
            n = len(M)
            res = [0] * n
            for i in range(n):
                for j in range(n):
                    res[i] = (res[i] + M[i][j] * v[j]) % MOD
            return res
        Tn = matpow(T, n - 2)
        vecn = matvec(Tn, vec)
        return sum(vecn) % MOD