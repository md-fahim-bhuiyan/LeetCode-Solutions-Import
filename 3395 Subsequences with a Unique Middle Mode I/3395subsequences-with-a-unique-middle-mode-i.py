class Solution:
    def subsequencesWithMiddleMode(self, nums: list[int]) -> int:
        MOD = 1_000_000_007
        ans = 0
        p = collections.Counter()
        s = collections.Counter(nums)

        def nC2(n: int) -> int:
            return n * (n - 1) // 2

        for i, a in enumerate(nums):
            s[a] -= 1

            l = i
            r = len(nums) - i - 1

            ans += nC2(l) * nC2(r)
            ans -= nC2(l - p[a]) * nC2(r - s[a])

            for b in p | s:
                if b == a:
                    continue

                ans -= p[a] * p[b] * s[b] * (r - s[a] - s[b])
                ans -= s[a] * s[b] * p[b] * (l - p[a] - p[b])
                ans -= nC2(p[b]) * s[a] * (r - s[a] - s[b])
                ans -= nC2(s[b]) * p[a] * (l - p[a] - p[b])

                ans -= nC2(p[b]) * s[a] * s[b]
                ans -= nC2(s[b]) * p[a] * p[b]

            ans %= MOD
            p[a] += 1

        return ans
