from collections import Counter

class Solution:
    def maxOperations(self, nums, k):
        freq = Counter(nums)
        ops = 0

        for num in list(freq.keys()):
            complement = k - num
            if complement not in freq:
                continue

            if complement == num:
                ops += freq[num] // 2
                freq[num] = 0
            else:
                pairs = min(freq[num], freq[complement])
                ops += pairs
                freq[num] -= pairs
                freq[complement] -= pairs

        return ops
