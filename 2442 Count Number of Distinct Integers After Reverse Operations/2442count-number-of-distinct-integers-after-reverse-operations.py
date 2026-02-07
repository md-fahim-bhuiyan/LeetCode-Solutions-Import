class Solution:
    def countDistinctIntegers(self, nums):
        def reversed_num(num):
            ans = 0
            while num > 0:
                ans = ans * 10 + num % 10
                num //= 10
            return ans

        nums_set = set(nums)
        for num in nums:
            nums_set.add(reversed_num(num))

        return len(nums_set)