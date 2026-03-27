class Solution:
    def checkEqualPartitions(self, nums, target):
        total_product = 1
        for num in nums:
            total_product *= num
        
        if total_product != target**2:
            return False
        
        n = len(nums)
        
        def backtrack(index, current_product):
            if current_product == target:
                return True
            if index == n or current_product > target:
                return False
            
            if backtrack(index + 1, current_product * nums[index]):
                return True
            if backtrack(index + 1, current_product):
                return True
                
            return False

        result = backtrack(0, 1)
        
        if result:
            count = 0
            for i in range(1 << n):
                p = 1
                subset_count = 0
                for j in range(n):
                    if (i >> j) & 1:
                        p *= nums[j]
                        subset_count += 1
                if p == target and 0 < subset_count < n:
                    return True
            return False
            
        return False