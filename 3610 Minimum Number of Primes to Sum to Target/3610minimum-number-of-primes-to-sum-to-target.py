class Solution:
    def minNumberOfPrimes(self, n: int, m: int) -> int:
        def sieveerathothene(m):
           primes=[True]*(m+1)
           primes[0]=False
           primes[1]=False
           i=2
           tab=[]
           while  i*i<=m:
                if primes[i]  :
                  for j  in range(i*i,m+1,i):
                       if primes[j]:
                             primes[j]=False
                i+=1
           for i in range(m+1):
                if primes[i]:
                    tab.append(i)
           return tab
        dp=[float('inf')]*(n+1)
        tab=sieveerathothene(7927)[:m]
        dp[0]=0
        for elment in range(n+1):
            for  i in range(len(tab)):
                  if elment-tab[i]>=0:
                    dp[elment]=min(dp[elment],dp[elment-tab[i]]+1)
        return dp[n] if  dp[n]!=float('inf') else -1
                