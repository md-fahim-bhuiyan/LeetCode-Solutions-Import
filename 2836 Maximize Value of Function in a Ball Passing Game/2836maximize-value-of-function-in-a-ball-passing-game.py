import math
class Solution:
    def getMaxFunctionValue(self, receiver, k):
        n = len(receiver)
        m = k.bit_length()
        jump = [[0]*m for _ in range(n)]
        summ = [[0]*m for _ in range(n)]
        for i in range(n):
            jump[i][0] = receiver[i]
            summ[i][0] = receiver[i]
        for j in range(1, m):
            for i in range(n):
                p = jump[i][j-1]
                jump[i][j] = jump[p][j-1]
                summ[i][j] = summ[i][j-1] + summ[p][j-1]
        ans = 0
        for i in range(n):
            s = i
            p = i
            for j in range(m):
                if k >> j & 1:
                    s += summ[p][j]
                    p = jump[p][j]
            ans = max(ans, s)
        return ans