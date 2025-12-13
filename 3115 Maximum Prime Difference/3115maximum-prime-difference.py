class Solution:
    def maximumPrimeDifference(self, nums: list[int]) -> int:
        # All primes up to 100
        primes = {2, 3, 5, 7, 11, 13, 17, 19, 23, 29,
                  31, 37, 41, 43, 47, 53, 59, 61, 67,
                  71, 73, 79, 83, 89, 97}
        
        first = -1
        last = -1
        
        for i, num in enumerate(nums):
            if num in primes:
                if first == -1:
                    first = i
                last = i
        
        return last - first
