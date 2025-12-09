class Solution:
    def smallerNumbersThanCurrent(self, nums):
        freq = [0] * 101
        for x in nums:
            freq[x] += 1
        
        prefix = [0] * 101
        for i in range(1, 101):
            prefix[i] = prefix[i-1] + freq[i-1]
        
        return [prefix[x] for x in nums]
