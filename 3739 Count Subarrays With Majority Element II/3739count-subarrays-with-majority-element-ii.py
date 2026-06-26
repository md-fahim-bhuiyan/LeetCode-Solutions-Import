from typing import List

class Solution:
    def countMajoritySubarrays(self, nums: List[int], target: int) -> int:
        # Map to +1 if equals target, else -1
        mapped = [1 if x == target else -1 for x in nums]

        # Prefix sums, with pref[0] = 0
        pref = [0]
        s = 0
        for v in mapped:
            s += v
            pref.append(s)

        # Coordinate compression
        vals = sorted(set(pref))
        idx = {v: i + 1 for i, v in enumerate(vals)}  # 1-based

        # Fenwick Tree
        size = len(vals)
        bit = [0] * (size + 2)

        def update(i: int, delta: int) -> None:
            while i <= size:
                bit[i] += delta
                i += i & -i

        def query(i: int) -> int:
            res = 0
            while i > 0:
                res += bit[i]
                i -= i & -i
            return res

        # Count pairs with pref[j] > pref[i]
        ans = 0
        for p in pref:
            c = idx[p]
            ans += query(c - 1)
            update(c, 1)

        return ans