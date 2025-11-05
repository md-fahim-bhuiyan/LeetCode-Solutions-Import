from collections import Counter
import functools

class Solution:
    def minimumIncompatibility(self, nums, k):
        n = len(nums)
        if n % k: 
            return -1
        
        m = n // k
        freq = Counter(nums)
        if any(v > k for v in freq.values()):
            return -1
        
        nums.sort()
        N = n
        full_mask = (1 << N) - 1
        
        # Precompute valid subsets of size m with no duplicates and their incompatibility.
        valid = {}
        for mask in range(1 << N):
            if bin(mask).count('1') != m:
                continue
            seen = set()
            lo = float('inf')
            hi = -float('inf')
            ok = True
            for i in range(N):
                if mask & (1 << i):
                    if nums[i] in seen:
                        ok = False
                        break
                    seen.add(nums[i])
                    lo = min(lo, nums[i])
                    hi = max(hi, nums[i])
            if ok:
                valid[mask] = hi - lo
        
        @functools.lru_cache(None)
        def dp(mask):
            if mask == full_mask:
                return 0
            res = float('inf')
            # choose next subset from unused bits
            unused = (~mask) & full_mask
            # iterate through valid subsets that are subset of unused
            for sub_mask, cost in valid.items():
                if (sub_mask & mask) == 0 and (sub_mask & unused) == sub_mask:
                    nxt = dp(mask | sub_mask)
                    if nxt != float('inf'):
                        res = min(res, nxt + cost)
            return res
        
        ans = dp(0)
        return ans if ans != float('inf') else -1
