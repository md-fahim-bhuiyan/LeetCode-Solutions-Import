class Solution:
    def longestSubarray(self, nums: list[int], k: int) -> int:
        n = len(nums)
        INF = n + 1

        first = [-1] * k
        last = [-1] * k
        order = [0]
        first[0] = last[0] = 0
        p = 0
        for i, a in enumerate(nums, 1):
            p = (p + a) % k
            if first[p] == -1:
                first[p] = i
                order.append(p)
            last[p] = i
        best = max(last[x] - first[x] for x in order)
        D = [0] + [(2 * a) % k for a in nums]
        nxt = [INF] * k
        next_same = [INF] * (n+1)
        for m in range(n, 0, -1):
            d = D[m]
            next_same[m] = nxt[d]
            nxt[d] = m
        cur = 0
        for x in order:
            f = first[x]
            while cur < f:
                cur += 1
                nxt[D[cur]] = next_same[cur]
            shifted = last[x:] + last[:x]
            cand = max((L for L, m in zip(shifted, nxt) if m <= L), default = -1)
            if cand - f > best:
                best = cand - f
        return best