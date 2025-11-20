class Solution:
    def minOperations(self,w1: str,w2: str) -> int:
        n = len(w1)
        s = [ord(c)-97 for c in w1]
        t = [ord(c)-97 for c in w2]
        INF = 10**9
        dp = [INF]*(n+1)
        dp[0] = 0
        for i in range(n):
            for j in range(i,n):
                m = 0
                cnt = {}
                for k in range(i,j+1):
                    if s[k]!=t[k]:
                        m += 1
                        cnt[(s[k],t[k])] = cnt.get((s[k],t[k]),0) + 1
                g = 0
                for (x,y),v in cnt.items():
                    if x<y:
                        g += min(v, cnt.get((y,x),0))
                cost0 = m - g
                m2 = 0
                cnt2 = {}
                for k in range(i,j+1):
                    a = s[j-(k-i)]
                    b = t[k]
                    if a!=b:
                        m2 += 1
                        cnt2[(a,b)] = cnt2.get((a,b),0) + 1
                g2 = 0
                for (x,y),v in cnt2.items():
                    if x<y:
                        g2 += min(v, cnt2.get((y,x),0))
                cost1 = 1 + m2 - g2
                c = cost0 if cost0<cost1 else cost1
                v = dp[i] + c
                if v < dp[j+1]:
                    dp[j+1] = v
        return dp[n]

        