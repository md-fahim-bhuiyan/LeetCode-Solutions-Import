from collections import Counter
class Solution:
    def firstUniqueFreq(self, nums: List[int]) -> int:
        count = Counter(nums)
        freq = Counter(count.values())
        for x in nums:
            if freq[count[x]] == 1:
                return x
        return -1