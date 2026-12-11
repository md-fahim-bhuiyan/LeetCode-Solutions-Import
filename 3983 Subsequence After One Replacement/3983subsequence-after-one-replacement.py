class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        len_s = len(s)
        len_t = len(t)
        
        left_match = [len_t] * len_s
        t_idx = 0
        for s_idx in range(len_s):
            while t_idx < len_t and t[t_idx] != s[s_idx]:
                t_idx += 1
            if t_idx < len_t:
                left_match[s_idx] = t_idx
                t_idx += 1
                
        if left_match[-1] < len_t:
            return True
            
        right_match = [-1] * len_s
        t_idx = len_t - 1
        for s_idx in range(len_s - 1, -1, -1):
            while t_idx >= 0 and t[t_idx] != s[s_idx]:
                t_idx -= 1
            if t_idx >= 0:
                right_match[s_idx] = t_idx
                t_idx -= 1
                
        for skip_idx in range(len_s):
            if skip_idx == 0:
                low_bound = -1
            else:
                low_bound = left_match[skip_idx - 1]
                
            if skip_idx == len_s - 1:
                high_bound = len_t
            else:
                high_bound = right_match[skip_idx + 1]
                
            if low_bound < len_t and high_bound > -1:
                if high_bound - low_bound >= 2:
                    return True
                    
        return False