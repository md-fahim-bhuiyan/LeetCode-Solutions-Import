class Solution:
    def countNoZeroPairs(self, n: int) -> int:
        digs = list(map(int, str(n)))[::-1]
        dp = [[[0]*3 for _ in range(3)] for _ in range(2)]
        dp[0][0][0] = 1
        for i, ni in enumerate(digs):
            ndp = [[[0]*3 for _ in range(3)] for _ in range(2)]
            for c in (0, 1):
                for sx in range(3):
                    for sy in range(3):
                        ways = dp[c][sx][sy]
                        if not ways:
                            continue
                        if sx == 0:
                            x_digits = ([(0, 0)] + [(d, 1) for d in range(1, 10)]) if i == 0 else [(0, 0)]
                        elif sx == 1:
                            x_digits = [(d, 1) for d in range(1, 10)] + [(0, 2)]
                        else:
                            x_digits = [(0, 2)]
                        if sy == 0:
                            y_digits = ([(0, 0)] + [(d, 1) for d in range(1, 10)]) if i == 0 else [(0, 0)]
                        elif sy == 1:
                            y_digits = [(d, 1) for d in range(1, 10)] + [(0, 2)]
                        else:
                            y_digits = [(0, 2)]
                        for dx, nsx in x_digits:
                            for dy, nsy in y_digits:
                                s = dx + dy + c
                                if s % 10 == ni:
                                    ndp[s // 10][nsx][nsy] += ways
            dp = ndp
        return dp[0][1][1] + dp[0][1][2] + dp[0][2][1] + dp[0][2][2]