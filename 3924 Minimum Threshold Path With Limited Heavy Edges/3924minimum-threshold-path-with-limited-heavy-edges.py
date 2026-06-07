class Solution:
    def minimumThreshold(self, n: int, edges: List[List[int]], source: int, target: int, k: int) -> int:
        from collections import deque
        g=[[]for _ in range(n)]
        for a,b,w in edges:
            g[a]+=(b,w),
            g[b]+=(a,w),
        def ok(x):
            d=[k+1]*n
            d[source]=0
            q=deque([source])
            while q:
                u=q.popleft()
                if u==target:return 1
                for v,w in g[u]:
                    c=w>x
                    y=d[u]+c
                    if y<d[v]and y<=k:
                        d[v]=y
                        (q.append,q.appendleft)[c<1](v)
            return 0
        l,r=0,max([0]+[e[2]for e in edges])
        if not ok(r):return -1
        while l<r:
            m=(l+r)//2
            if ok(m):r=m
            else:l=m+1
        return l