class Solution:
    def shadowPairs(self, nums: list[int]) -> int:
        n = len(nums)
        ans = 0

        nxt = [n] * n
        stk = []
        for i in range(n):
            while stk and nums[stk[-1]] > nums[i]:
                nxt[stk.pop()] = i
            stk.append(i)

        pairs = sorted([(nums[i], i) for i in range(n)], reverse=True)

        bit = [0] * (n + 1)

        def add(idx, val):
            while idx <= n:
                bit[idx] += val
                idx += idx & (-idx)

        def query(idx):
            res = 0
            while idx > 0:
                res += bit[idx]
                idx -= idx & (-idx)
            return res

        ptr = 0
        while ptr < n:
            start = ptr
            val = pairs[ptr][0]
            while ptr < n and pairs[ptr][0] == val:
                ptr += 1

            for k in range(start, ptr):
                idx = pairs[k][1]
                r = nxt[idx] - 1
                if r > idx:
                    ans += query(r + 1) - query(idx + 1)

            for k in range(start, ptr):
                add(pairs[k][1] + 1, 1)

        return ans