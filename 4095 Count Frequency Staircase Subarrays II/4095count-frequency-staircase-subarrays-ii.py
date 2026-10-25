class Solution(object):
    def countStaircase(self, nums):
        n = len(nums)
        positions = {}
        occ_idx = [0] * n
        for i, x in enumerate(nums):
            if x not in positions:
                positions[x] = []
            occ_idx[i] = len(positions[x])
            positions[x].append(i)
        ans = 0
        for left in range(n):
            seen = {}
            k = 0
            low = left
            high = n - 1
            p = left
            while p < n:
                x = nums[p]
                k += 1
                seen[x] = k
                arr = positions[x]
                idx = occ_idx[p]
                target_idx = idx + k - 1
                if target_idx >= len(arr):
                    break
                low = max(low, arr[target_idx])
                next_idx = idx + k
                if next_idx < len(arr):
                    high = min(high, arr[next_idx] - 1)
                if low > high:
                    break
                q = p + 1
                while q <= high and nums[q] in seen:
                    q += 1
                segment_high = min(high, q - 1)
                if low <= segment_high:
                    ans += segment_high - low + 1
                if q > high:
                    break
                p = q
        return ans