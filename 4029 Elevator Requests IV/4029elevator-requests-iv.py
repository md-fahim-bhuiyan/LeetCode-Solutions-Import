class Solution:
    def elevatorRequests(self, n: int, start: int, requests: list[list[int]]) -> int:
        req = {}
        for t,f in requests:
            if f not in req:
                req[f] = t
            req[f] = max(t,req[f])
        req = sorted([(f,req[f]) for f in req],key = lambda x:x[0])
        M = len(req)
        def possible(T):
            dp = [[[inf,inf] for _ in range(M)] for _ in range(M)]
            for i in range(M):
                dp[i][i][0] = dp[i][i][1] = 0
            for length in range(2,M+1):
                for l in range(M-length+1):
                    r = l+length-1
                    pret1 = dp[l+1][r][0]
                    nt = pret1+req[l+1][0]-req[l][0]
                    if nt <= T-req[l][1]:
                        dp[l][r][0] = min(dp[l][r][0],nt)
                    pret2 = dp[l+1][r][1]
                    nt = pret2+req[r][0]-req[l][0]
                    if nt <= T-req[l][1]:
                        dp[l][r][0] = min(dp[l][r][0],nt)
                    pret1 = dp[l][r-1][0]
                    nt = pret1+req[r][0]-req[l][0]
                    if nt <= T-req[r][1]:
                        dp[l][r][1] = min(dp[l][r][1],nt)
                    pret2 = dp[l][r-1][1]
                    nt = pret2+req[r][0]-req[r-1][0]
                    if nt <= T-req[r][1]:
                        dp[l][r][1] = min(dp[l][r][1],nt)
            return min(dp[0][M-1][0]+abs(req[0][0]-start),dp[0][M-1][1]+abs(req[M-1][0]-start)) <= T
        lo = max(t for f,t in req)
        hi = lo+2*(n-1)
        while lo < hi:
            mid = (lo+hi)//2
            if possible(mid):
                hi = mid
            else:
                lo = mid+1
        return lo