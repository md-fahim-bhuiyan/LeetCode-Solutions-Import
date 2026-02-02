class Solution:
    def minimumK(self, nums: list[int]) -> int:
        def can_reduce(k: int) -> bool:
            total_ops = 0
            for x in nums:
                total_ops += (x + k - 1) // k
            return total_ops <= k * k
        low = 1
        high = max(max(nums), len(nums))
        ans = high
        while low <= high:
            mid = (low + high) // 2
            if mid == 0:
                low = 1
                continue
                
            if can_reduce(mid):
                ans = mid
                high = mid - 1
            else:
                low = mid + 1 
        return ans