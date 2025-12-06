class Solution:
    def countPartitions(self, nums: List[int], k: int) -> int:
        MOD, n = 10**9+7,  len(nums)
        dp = [0] * (n + 1)
        ps = [0] * (n + 1)
        dp[0] = 1; ps[0] = 1;  l = 0
        
        maxdq = deque()
        mindq = deque()
        for i in range(n):
            while maxdq and nums[i] > nums[maxdq[-1]]:
                maxdq.pop()
                
            maxdq.append(i)
            while mindq and nums[i] < nums[mindq[-1]]:
                mindq.pop()
                
            mindq.append(i)
            while nums[maxdq[0]] - nums[mindq[0]] > k:
                l += 1
                if maxdq[0] < l: maxdq.popleft()
                if mindq[0] < l: mindq.popleft()
                    
            dp[i+1] = ps[i] - (ps[l-1] if l > 0 else 0)
            dp[i+1] %= MOD
            ps[i+1] = (ps[i] + dp[i+1]) % MOD
            
        return dp[n]