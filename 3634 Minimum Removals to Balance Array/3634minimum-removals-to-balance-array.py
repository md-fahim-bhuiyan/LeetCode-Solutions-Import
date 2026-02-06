class Solution:
    def minRemoval(self, nums: List[int], k: int) -> int:
        nums.sort()
        n = len(nums)
        max_size = 1
        
        for i in range(n):
            left = i
            right = n - 1
            while left <= right:
                mid = (left + right) // 2
                if nums[mid] <= nums[i] * k:
                    max_size = max(max_size, mid - i + 1)
                    left = mid + 1
                else:
                    right = mid - 1
        
        return n - max_size