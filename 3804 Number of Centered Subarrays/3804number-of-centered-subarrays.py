class Solution:
    def centeredSubarrays(self, nums: List[int]) -> int:
        n, count = len(nums), 0
        
        for i in range(n):
            current_sum = 0
            seen = set()
            for j in range(i, n):
                val = nums[j]
                current_sum += val
                seen.add(val)
                if current_sum in seen:
                    count += 1
                    
        return count