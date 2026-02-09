from collections import deque

class Solution:
    def countSubarrays(self, nums: list[int], k: int) -> int:
        n = len(nums)
        min_q = deque()
        max_q = deque()
        left = 0
        ans = 0
        
        for right in range(n):
            while min_q and nums[min_q[-1]] >= nums[right]:
                min_q.pop()
            min_q.append(right)
            
            while max_q and nums[max_q[-1]] <= nums[right]:
                max_q.pop()
            max_q.append(right)            
            while left <= right:
                curr_max = nums[max_q[0]]
                curr_min = nums[min_q[0]]
                cost = (curr_max - curr_min) * (right - left + 1)
                
                if cost <= k:
                    break
                
                left += 1
                if min_q[0] < left:
                    min_q.popleft()
                if max_q[0] < left:
                    max_q.popleft()
            ans += (right - left + 1)
            
        return ans