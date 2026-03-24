class Solution:
    def countGoodSubarrays(self, nums: list[int]) -> int:
        last = {}
        prev = []
        ans = 0

        for r, x in enumerate(nums):
            last[x] = r

            cur = [(x, r)]
            for v, l in prev:
                nv = v | x
                if nv == cur[-1][0]:
                    cur[-1] = (nv, l)
                else:
                    cur.append((nv, l))

            for i, (v, l) in enumerate(cur):
                rr = r if i == 0 else cur[i - 1][1] - 1
                p = last.get(v, -1)
                if p >= l:
                    ans += min(rr, p) - l + 1

            prev = cur

        return ans