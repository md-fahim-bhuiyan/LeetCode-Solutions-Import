class Solution:
    def countSpecialIntegers(self, nums: list[int]) -> int:
        first = {}
        last = {}
        for i, num in enumerate(nums):
            if num not in first:
                first[num] = i
            last[num] = i
        
        ans = 0
        for num in first:
            start = first[num]
            end = last[num]
            if all(nums[i] == num for i in range(start, end + 1)):
                ans += 1
                
        return ans