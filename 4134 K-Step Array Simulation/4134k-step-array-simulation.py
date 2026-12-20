class Solution(object):
    def simulateArray(self, nums, k):
        n = len(nums)

        for _ in range(k):
            updated = nums[:]

            for i in range(n):
                if i > 0 and nums[i] > nums[i - 1]:
                    updated[i] += 1

                if i < n - 1 and nums[i] <= nums[i + 1]:
                    updated[i] -= 1

            nums = updated

        return nums