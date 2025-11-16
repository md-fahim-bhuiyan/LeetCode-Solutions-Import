class Solution:
    def countStableSubarrays(self, nums: List[int], queries: List[List[int]]) -> List[int]:
        from bisect import bisect_right
        n = len(nums)
        segs = []
        i = 0
        while i < n:
            s = i
            while i+1 < n and nums[i] <= nums[i+1]:
                i += 1
            e = i
            L = e - s + 1
            segs.append((s, e, L, L*(L+1)//2))
            i += 1
        starts = [s for s,_,_,_ in segs]
        pref = [0]
        for _,_,_,cnt in segs:
            pref.append(pref[-1] + cnt)
        ans = []
        for l, r in queries:
            i = bisect_right(starts, l) - 1
            j = bisect_right(starts, r) - 1
            if i == j:
                m = r - l + 1
                ans.append(m*(m+1)//2)
                continue
            s_i, e_i, _, _ = segs[i]
            s_j, e_j, _, _ = segs[j]
            left_len = e_i - l + 1
            right_len = r - s_j + 1
            res = left_len*(left_len+1)//2 + right_len*(right_len+1)//2
            if i+1 <= j-1:
                res += pref[j] - pref[i+1]
            ans.append(res)
        return ans