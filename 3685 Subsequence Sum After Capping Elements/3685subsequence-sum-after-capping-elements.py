from typing import List

class Solution:
    def subsequenceSumAfterCapping(self, nums: List[int], k: int) -> List[bool]:
        n = len(nums)
        cnt = [0] * (n + 1)
        for v in nums:
            if v > n:
                cnt[n] += 1
            else:
                cnt[v] += 1

        ge = [0] * (n + 2)
        for x in range(n, 0, -1):
            ge[x] = cnt[x] + ge[x + 1]

        ans = [False] * n
        mask = (1 << (k + 1)) - 1

        for x in range(1, n + 1):
            dp = 1
            done = False
            for v in range(1, x):
                c = cnt[v]
                if c == 0:
                    continue
                power = 1
                while c > 0:
                    take = min(power, c)
                    shift = v * take
                    dp |= (dp << shift) & mask
                    if (dp >> k) & 1:
                        done = True
                        break
                    c -= take
                    power <<= 1
                if done:
                    break
            if not done:
                c = ge[x]
                power = 1
                while c > 0:
                    take = min(power, c)
                    shift = x * take
                    dp |= (dp << shift) & mask
                    if (dp >> k) & 1:
                        break
                    c -= take
                    power <<= 1
            ans[x - 1] = bool((dp >> k) & 1)

        return ans