class Solution:
    def compareBitonicSums(self, nums: list[int]) -> int:
        n = len(nums)
        p = 0
        for i in range(1,n):
            if nums[i] > nums[p]:
                p = i
        a = sum(nums[:p+1])
        b = sum(nums[p:])
        if a > b:
            return 0
        if b > a:
            return 1
        return -1
        