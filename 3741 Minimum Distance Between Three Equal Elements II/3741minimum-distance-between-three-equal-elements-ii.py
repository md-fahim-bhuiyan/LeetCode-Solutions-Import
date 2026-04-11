class Solution:
    def minimumDistance(self, nums: list[int]) -> int:
        from collections import defaultdict

        pos = defaultdict(list)
        for i, val in enumerate(nums):
            pos[val].append(i)

        ans = float('inf')
        for v in pos.values():
            if len(v) < 3:
                continue
            for i in range(len(v) - 2):
                a, b, c = v[i], v[i + 1], v[i + 2]
                dist = abs(a - b) + abs(b - c) + abs(c - a)
                ans = min(ans, dist)
        return ans if ans != float('inf') else -1
