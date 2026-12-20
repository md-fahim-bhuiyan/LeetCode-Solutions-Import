class Solution:
    def countConsistent(self, nums: list[int]) -> int:
        last_pos = {}
        ands = []
        ans = 0
        
        for r, x in enumerate(nums):
            last_pos[x] = r
            new_ands = []
            for val, start, end in ands:
                nval = val & x
                if new_ands and new_ands[-1][0] == nval:
                    new_ands[-1][2] = end
                else:
                    new_ands.append([nval, start, end])
                    
            if new_ands and new_ands[-1][0] == x:
                new_ands[-1][2] = r
            else:
                new_ands.append([x, r, r])
            ands = new_ands
            
            for val, start, end in ands:
                pos = last_pos.get(val, -1)
                if pos >= start:
                    ans += min(end, pos) - start + 1
                    
        return ans