class Solution:
    def getSum(self, nums: List[int]) -> int:
        T = [-2, -1] + [-1] * (2 * len(nums))
        T[2::2] = nums
        T.append(-3)
        
        N = len(T)
        P = [0] * N
        C = 0
        R = 0
        
        for i in range(1, N - 1):
            if R > i:
                P[i] = min(R - i, P[2 * C - i])
            
            p_i = P[i]
            while T[i - 1 - p_i] == T[i + 1 + p_i]:
                p_i += 1
            P[i] = p_i
            
            if i + p_i > R:
                C = i
                R = i + p_i
                
        pref = [0] + list(accumulate(nums))
        
        max_sum = 0
        for i in range(1, N - 1):
            p_i = P[i]
            if p_i > 0:
                start = (i - 1 - p_i) // 2
                sum_val = pref[start + p_i] - pref[start]
                if sum_val > max_sum:
                    max_sum = sum_val
                    
        return max_sum