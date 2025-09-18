class Solution:
    def numDecodings(self, s: str) -> int:
        MOD = 10**9 + 7
        n = len(s)

        def count1(c: str) -> int:
            if c == '*':
                return 9
            return 0 if c == '0' else 1

        def count2(c1: str, c2: str) -> int:
            if c1 == '*' and c2 == '*':
                return 15  # "11-19" and "21-26"
            if c1 == '*':
                if '0' <= c2 <= '6':
                    return 2  # "1x" or "2x"
                else:
                    return 1  # only "1x"
            if c2 == '*':
                if c1 == '1':
                    return 9  # "11-19"
                if c1 == '2':
                    return 6  # "21-26"
                return 0
            return int(c1 == '1' or (c1 == '2' and '0' <= c2 <= '6'))

        dp = [0] * (n + 1)
        dp[n] = 1
        dp[n - 1] = count1(s[n - 1])

        for i in range(n - 2, -1, -1):
            dp[i] = (count2(s[i], s[i + 1]) * dp[i + 2] + 
                     count1(s[i]) * dp[i + 1]) % MOD

        return dp[0]
