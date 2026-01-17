class Solution:
    def minOperations(self, nums1: list[int], nums2: list[int]) -> int:
        if len(nums1) * 6 < len(nums2) or len(nums2) * 6 < len(nums1):
            return -1
        
        sum1, sum2 = sum(nums1), sum(nums2)
        
        if sum1 > sum2:
            return self.minOperations(nums2, nums1)
        
        count = [0] * 6
        for x in nums1:
            count[6 - x] += 1
        for x in nums2:
            count[x - 1] += 1
            
        ans = 0
        diff = sum2 - sum1
        
        for i in range(5, 0, -1):
            if diff <= 0:
                break
            
            take = min(count[i], (diff + i - 1) // i)
            diff -= take * i
            ans += take
            
        return ans