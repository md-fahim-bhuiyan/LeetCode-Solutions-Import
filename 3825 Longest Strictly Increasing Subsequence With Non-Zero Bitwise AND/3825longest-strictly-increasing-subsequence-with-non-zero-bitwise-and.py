from bisect import bisect_left
class Solution:
    def longestSubsequence(self, nums: list[int]) -> int:
        max_length = 0
        for bit in range(31):
            filtered = [x for x in nums if (x >> bit) & 1]
            if not filtered:
                continue
            tails = []
            for x in filtered:
                idx = bisect_left(tails, x)
                if idx < len(tails):
                   
                    tails[idx] = x
                else:
                    tails.append(x)
            max_length = max(max_length, len(tails))
        return max_length