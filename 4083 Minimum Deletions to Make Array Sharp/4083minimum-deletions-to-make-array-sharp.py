class Solution(object):
    def minDeletions(self, nums):
        deletions = 0
        for i in range(1, len(nums)):
            if nums[i] == nums[i - 1]:
                deletions += 1

        return deletions