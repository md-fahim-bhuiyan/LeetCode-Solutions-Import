class Solution:
    def countSuffix(self, nums: list[int], target: list[int]) -> list[int]:
        n, m = len(nums), len(target)
        s = nums + [-1] + target
        total_len = len(s)
        z = [0] * total_len
        l = r = 0
        for i in range(1, total_len):
            if i <= r:
                z[i] = min(r - i + 1, z[i - l])
            while i + z[i] < total_len and s[z[i]] == s[i + z[i]]:
                z[i] += 1
            if i + z[i] - 1 > r:
                l, r = i, i + z[i] - 1

        last_inc = [-1] * m
        curr_inc = -1
        for i in range(1, m):
            if target[i - 1] < target[i]:
                curr_inc = i - 1
            last_inc[i] = curr_inc

        freq = {}
        for x in nums:
            freq[x] = freq.get(x, 0) + 1
        diff = len(freq)

        def update(val: int, delta: int):
            nonlocal diff
            prev = freq.get(val, 0)
            if prev == 0:
                diff += 1
            curr = prev + delta
            freq[val] = curr
            if curr == 0:
                diff -= 1

        for i in range(n):
            update(target[i], -1)

        ans = [0] * (m - n + 1)
        for k in range(m - n + 1):
            if diff == 0:
                hi = min(z[n + 1 + k], n - 1)
                lo = max(0, last_inc[k + n - 1] - k + 1)
                if hi >= lo:
                    ans[k] = hi - lo + 1
            if k + n < m:
                update(target[k], 1)
                update(target[k + n], -1)

        return ans