class Solution:
    def minXor(self, a: List[int], k: int) -> int:
        n=len(a)
        p=[0]*(n+1)
        for i in range(n): p[i+1]=p[i]^a[i]
        d=[[float('inf')]*(n+1) for _ in range(k+1)]
        d[0][0]=0
        for j in range(1,k+1):
            for i in range(j,n+1):
                m=float('inf')
                for t in range(j-1,i):
                    x=p[i]^p[t]
                    y=d[j-1][t] if d[j-1][t]>x else x
                    if y<m: m=y
                d[j][i]=m
        return d[k][n]