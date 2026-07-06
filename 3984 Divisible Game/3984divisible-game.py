class Solution:
    def divisibleGame(self, nums: list[int]) -> int:
        mod_val = 10**9 + 7
        
        possible_k = {2}
        for element in nums:
            if element > 1:
                factor = 1
                while factor * factor <= element:
                    if element % factor == 0:
                        if factor > 1:
                            possible_k.add(factor)
                        if element // factor > 1:
                            possible_k.add(element // factor)
                    factor += 1
                    
        sorted_k = sorted(list(possible_k))
        
        highest_score = -float('inf')
        selected_k = 2
        
        for current_k in sorted_k:
            best_subarray_sum = -float('inf')
            running_total = 0
            
            for item in nums:
                current_weight = item if item % current_k == 0 else -item
                running_total += current_weight
                
                if running_total > best_subarray_sum:
                    best_subarray_sum = running_total
                if running_total < 0:
                    running_total = 0
                    
            if best_subarray_sum > highest_score:
                highest_score = best_subarray_sum
                selected_k = current_k
                
        final_product = highest_score * selected_k
        return final_product % mod_val