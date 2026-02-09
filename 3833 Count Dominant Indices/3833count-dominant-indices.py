class Solution:
    def dominantIndices(self, nums: list[int]) -> int:
        n = len(nums)
        dominant_count = 0
        for i in range(n - 1):
            right_elements = nums[i + 1:]
            sum_right = sum(right_elements)
            count_right = len(right_elements)
            if nums[i] * count_right > sum_right:
                dominant_count += 1           
        return dominant_count