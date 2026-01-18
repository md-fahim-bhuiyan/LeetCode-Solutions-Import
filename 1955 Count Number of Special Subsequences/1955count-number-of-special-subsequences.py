class Solution:
    def countSpecialSubsequences(self, nums: list[int]) -> int:
        MOD = 10**9 + 7
        count0 = 0
        count1 = 0
        count2 = 0
        
        for x in nums:
            if x == 0:
                count0 = (2 * count0 + 1) % MOD
            elif x == 1:
                count1 = (2 * count1 + count0) % MOD
            elif x == 2:
                count2 = (2 * count2 + count1) % MOD
                
        return count2