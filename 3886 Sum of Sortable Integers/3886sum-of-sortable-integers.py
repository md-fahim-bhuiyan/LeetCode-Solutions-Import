class Solution:
    def sortableIntegers(self, nums: list[int]) -> int:
        n = len(nums)
        sorted_nums = sorted(nums)
        
        def can_sort_block(sub, target):
            k = len(sub)
            if k <= 1:
                return sub == target
            
            drops = []
            for i in range(k - 1):
                if sub[i] > sub[i+1]:
                    drops.append(i)
            
            if len(drops) == 0:
                return sub == target
            elif len(drops) == 1:
                i = drops[0]
                return (sub[i+1:] + sub[:i+1]) == target
            else:
                return False

        total_sum = 0
        
        # Find all divisors of n
        divisors = []
        for k in range(1, int(n**0.5) + 1):
            if n % k == 0:
                divisors.append(k)
                if k * k != n:
                    divisors.append(n // k)
                    
        for divisor in divisors:
            valid = True
            for i in range(0, n, divisor):
                sub = nums[i:i+divisor]
                target = sorted_nums[i:i+divisor]
                if not can_sort_block(sub, target):
                    valid = False
                    break
            if valid:
                total_sum += divisor
                
        return total_sum