class Solution:
    def minimumDistance(self, nums: list[int]) -> int:
        from collections import defaultdict
        indices = defaultdict(list)
        for i, num in enumerate(nums):
            indices[num].append(i)
        
        res = float('inf')
        for idx_list in indices.values():
            if len(idx_list) >= 3:
                for j in range(2, len(idx_list)):
                    i1, i2, i3 = idx_list[j-2], idx_list[j-1], idx_list[j]
                    dist = abs(i1 - i2) + abs(i2 - i3) + abs(i3 - i1)
                    res = min(res, dist)
        return res if res !=float('inf') else -1        