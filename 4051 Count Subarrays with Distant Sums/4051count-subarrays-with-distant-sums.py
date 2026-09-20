class Solution:
    def distantSubarrays(self, nums: list[int], goal: int, k: int) -> int:
        n = len(nums)

        if k == 0:
            return n * (n + 1) // 2

        prefix = [0]
        for x in nums:
            prefix.append(prefix[-1] + x)

        values = sorted(set(prefix))
        m = len(values)

        bit = [0] * (m + 1)

        def update(i):
            i += 1
            while i <= m:
                bit[i] += 1
                i += i & -i

        def query(i):
            res = 0
            while i > 0:
                res += bit[i]
                i -= i & -i
            return res

        low = goal - k + 1
        high = goal + k - 1

        close = 0

        update(bisect_left(values, 0))

        for p in prefix[1:]:
            left = p - high
            right = p - low

            l = bisect_left(values, left)
            r = bisect_right(values, right)

            close += query(r) - query(l)

            update(bisect_left(values, p))

        total = n * (n + 1) // 2
        return total - close