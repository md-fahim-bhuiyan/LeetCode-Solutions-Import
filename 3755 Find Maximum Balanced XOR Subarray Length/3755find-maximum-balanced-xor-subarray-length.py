class Solution:
    def maxBalancedSubarray(self, nums: List[int]) -> int:
        prefix_xor = 0
        balance = 0
        max_length = 0
        
        seen = {(0, 0): -1}
        
        for j in range(len(nums)):
            num = nums[j]
            
            prefix_xor ^= num
            
            if num & 1:
                balance -= 1
            else:
                balance += 1
            
            current_state = (prefix_xor, balance)
            
            if current_state in seen:
                start_index = seen[current_state]
                current_length = j - start_index
                max_length = max(max_length, current_length)
            else:
                seen[current_state] = j
                
        return max_length