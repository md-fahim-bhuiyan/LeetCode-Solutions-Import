from collections import deque

class Solution:
    def maxTargetNodes(self, edges1, edges2):
        def parity_counts(n, edges):
            g=[[] for _ in range(n)]
            for u,v in edges:
                g[u].append(v); g[v].append(u)
            parity=[-1]*n
            q=deque([0])
            parity[0]=0
            cnt=[1,0]
            while q:
                u=q.popleft()
                for v in g[u]:
                    if parity[v]==-1:
                        parity[v]=parity[u]^1
                        cnt[parity[v]]+=1
                        q.append(v)
            return parity,cnt
        
        n=len(edges1)+1
        m=len(edges2)+1
        p1,cnt1=parity_counts(n,edges1)
        p2,cnt2=parity_counts(m,edges2)
        best2=max(cnt2)
        ans=[cnt1[p1[i]]+best2 for i in range(n)]
        return ans
