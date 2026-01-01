class Solution:
    def count(self, num1: str, num2: str, min_sum: int, max_sum: int) -> int:
        MOD = 10**9 + 7

        def countUpTo(num: str) -> int:
            n = len(num)
            memo = {}

            def dp(pos, s, tight):
                if s > max_sum:
                    return 0
                if pos == n:
                    return 1 if min_sum <= s <= max_sum else 0

                if not tight and (pos, s) in memo:
                    return memo[(pos, s)]

                limit = int(num[pos]) if tight else 9
                res = 0

                for d in range(limit + 1):
                    res = (res + dp(pos + 1, s + d, tight and d == limit)) % MOD

                if not tight:
                    memo[(pos, s)] = res

                return res

            return dp(0, 0, True)

        def minus_one(s):
            arr = list(s)
            i = len(arr) - 1
            while i >= 0 and arr[i] == '0':
                arr[i] = '9'
                i -= 1
            if i >= 0:
                arr[i] = str(ord(arr[i]) - ord('0') - 1)
            return ''.join(arr).lstrip('0') or '0'

        return (countUpTo(num2) - countUpTo(minus_one(num1))) % MOD
