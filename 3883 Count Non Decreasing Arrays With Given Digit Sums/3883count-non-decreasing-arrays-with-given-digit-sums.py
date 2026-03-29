class Solution:
    def countArrays(self, digitSum: list[int]) -> int:
        mod = 1000000007
        limit = 5000

        ds = [0] * (limit + 1)
        for x in range(1, limit + 1):
            ds[x] = ds[x // 10] + (x % 10)

        first = digitSum[0]
        prev = [0] * (limit + 1)

        for val in range(limit + 1):
            if ds[val] == first:
                prev[val] = 1

        for i in range(1, len(digitSum)):
            need = digitSum[i]
            cur = [0] * (limit + 1)
            run = 0

            for val in range(limit + 1):
                run += prev[val]
                if run >= mod:
                    run -= mod

                if ds[val] == need:
                    cur[val] = run

            prev = cur

        ans = 0
        for v in prev:
            ans += v
            if ans >= mod:
                ans -= mod

        return ans