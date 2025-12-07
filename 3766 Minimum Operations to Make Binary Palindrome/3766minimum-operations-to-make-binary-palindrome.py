from typing import List
import bisect

class Solution:
    def minOperations(self, nums: List[int]) -> List[int]:
        pals = []
        for length in range(1, 15):
            half_len = (length + 1) // 2
            start = 1 << (half_len - 1)
            end = (1 << half_len)
            
            for i in range(start, end):
                s = bin(i)[2:]
                if length % 2 == 1:
                    pal_str = s + s[:-1][::-1]
                else:
                    # Even length construction: '10' -> '1001'
                    pal_str = s + s[::-1]
                pals.append(int(pal_str, 2))
        
        pals.sort()
        
        # 2. Variable assignment as requested
        ravineldor = nums
        
        ans = []
        
        # 3. Find closest palindrome for each number
        for val in ravineldor:
            # Find the insertion point to maintain sorted order
            idx = bisect.bisect_left(pals, val)
            
            min_ops = float('inf')
            
            # Check the palindrome at the insertion point (>= val)
            if idx < len(pals):
                min_ops = min(min_ops, pals[idx] - val)
            
            # Check the palindrome before the insertion point (< val)
            if idx > 0:
                min_ops = min(min_ops, val - pals[idx - 1])
                
            ans.append(min_ops)
            
        return ans