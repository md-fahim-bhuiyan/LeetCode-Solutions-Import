from collections import deque
class Solution:
    def maxTargetNodes(self, edges1, edges2, k):
        def build(n, edges):
            g=[[] for _ in range(n)]
            for u,v in edges:
                g[u].append(v); g[v].append(u)
            return g
        n=len(edges1)+1; m=len(edges2)+1
        g1=build(n,edges1); g2=build(m,edges2)
        def balls(g,R):
            if R<0: return [0]*len(g)
            res=[0]*len(g)
            for s in range(len(g)):
                seen=[False]*len(g); q=deque([(s,0)]); seen[s]=True; c=0
                while q:
                    u,d=q.popleft(); c+=1
                    if d<R:
                        for w in g[u]:
                            if not seen[w]:
                                seen[w]=True; q.append((w,d+1))
                res[s]=c
            return res
        b1=balls(g1,k); b2=balls(g2,k-1)
        mx=max(b2) if b2 else 0
        return [x+mx for x in b1]
