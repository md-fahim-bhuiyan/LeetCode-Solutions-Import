class Solution:
    def minPartitionScore(self, nums: list[int], k: int) -> int:
        n = len(nums)
        prefix_sum = [0] * (n + 1)
        for i in range(n):
            prefix_sum[i + 1] = prefix_sum[i] + nums[i]

        def get_value(i, p):
            s = prefix_sum[i] - prefix_sum[p]
            return (s * (s + 1)) // 2

      
        dp = [get_value(i, 0) for i in range(n + 1)]

        def compute(j, i_start, i_end, p_start, p_end, prev_dp, curr_dp):
            if i_start > i_end:
                return
            
            mid = (i_start + i_end) // 2
            best_p = -1
            best_val = float('inf')
            
            #
            for p in range(p_start, min(mid, p_end + 1)):
                current_val = prev_dp[p] + get_value(mid, p)
                if current_val < best_val:
                    best_val = current_val
                    best_p = p
            
            curr_dp[mid] = best_val
          
            compute(j, i_start, mid - 1, p_start, best_p, prev_dp, curr_dp)
            compute(j, mid + 1, i_end, best_p, p_end, prev_dp, curr_dp)

       
        for j in range(2, k + 1):
            new_dp = [float('inf')] * (n + 1)
            
            compute(j, j, n, j - 1, n - 1, dp, new_dp)
            dp = new_dp
            
        return dp[n]