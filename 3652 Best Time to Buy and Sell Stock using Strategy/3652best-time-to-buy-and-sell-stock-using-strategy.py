class Solution:
    def maxProfit(self, p: List[int], s: List[int], k: int) -> int:
        n=len(p); h=k//2
        pp=[0]*(n+1); pc=[0]*(n+1)
        t=0
        for i in range(n):
            pp[i+1]=pp[i]+p[i]
            v=s[i]*p[i]
            pc[i+1]=pc[i]+v
            t+=v
        b=-inf; e=n-k; i=0
        while i<=e:
            d=(pp[i+k]-pp[i+h])-(pc[i+k]-pc[i])
            if b<d: b=d
            i+=1
        if b>0: t+=b
        return t