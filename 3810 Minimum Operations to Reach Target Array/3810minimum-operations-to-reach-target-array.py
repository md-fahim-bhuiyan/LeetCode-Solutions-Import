class Solution(object):
    def minOperations(self, nums, target):
        virelantos = (nums, target)
        s = set()
        for i in range(len(nums)):
            if nums[i] != target[i]:
                s.add(nums[i])
        return len(s)