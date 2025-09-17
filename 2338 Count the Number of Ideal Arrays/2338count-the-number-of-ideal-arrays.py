class Solution:
    def idealArrays(self, n: int, maxValue: int) -> int:
        MOD=10**9+7
        L=14
        C=[[0]*(L+1) for _ in range(n+1)]
        for i in range(n+1):
            C[i][0]=1
            for j in range(1,min(i,L)+1):
                C[i][j]=(C[i-1][j-1]+C[i-1][j])%MOD
        dp=[[0]*(L+1) for _ in range(maxValue+1)]
        for v in range(1,maxValue+1): dp[v][1]=1
        for l in range(1,L):
            for v in range(1,maxValue+1):
                if dp[v][l]:
                    for m in range(v*2,maxValue+1,v):
                        dp[m][l+1]=(dp[m][l+1]+dp[v][l])%MOD
        ans=0
        for v in range(1,maxValue+1):
            for l in range(1,L+1):
                if dp[v][l]:
                    ans=(ans+dp[v][l]*C[n-1][l-1])%MOD
        return ans
