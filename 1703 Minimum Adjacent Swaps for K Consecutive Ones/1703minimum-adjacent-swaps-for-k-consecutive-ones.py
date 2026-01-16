class Solution:
    def minMoves(self, nums: list[int], k: int) -> int:
        ones = [i for i, num in enumerate(nums) if num == 1]
        
        def get_med_index(i):
            return (i + (i + k - 1)) // 2
            
        median_idx = ones[get_med_index(0)]
        moves = 0
        for i in range(k):
            moves += abs(ones[i] - median_idx)
            
        ans = moves
        for i in range(1, len(ones) - k + 1):
            old_median_val = ones[get_med_index(i - 1)]
            new_median_val = ones[get_med_index(i)]
            
            if k % 2 == 1:
                moves += new_median_val - old_median_val
            
            moves -= new_median_val - ones[i - 1]
            moves += ones[i + k - 1] - new_median_val
            ans = min(ans, moves)
            
        def n_th_sum(n):
            return n * (n + 1) // 2
            
        return ans - n_th_sum((k - 1) // 2) - n_th_sum(k // 2)