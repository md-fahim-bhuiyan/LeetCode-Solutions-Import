class Solution:
    def canChoose(self, groups: list[list[int]], nums: list[int]) -> bool:
        i = 0
        
        for group in groups:
            n_group = len(group)
            found = False
            
            while i + n_group <= len(nums):
                if nums[i : i + n_group] == group:
                    i += n_group
                    found = True
                    break
                else:
                    i += 1
            
            if not found:
                return False
                
        return True