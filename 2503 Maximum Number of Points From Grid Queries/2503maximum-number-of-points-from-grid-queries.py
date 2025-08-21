from typing import List
import heapq

class Solution:
    def maxPoints(self, g: List[List[int]], qs: List[int]) -> List[int]:
        m, n, d = len(g), len(g[0]), [(1,0),(-1,0),(0,1),(0,-1)]
        arr = sorted((v,i) for i,v in enumerate(qs))
        ans, vis = [0]*len(qs), [[0]*n for _ in range(m)]
        h, vis[0][0], cnt = [(g[0][0],0,0)], 1, 0
        for v,i in arr:
            while h and h[0][0] < v:
                x,r,c = heapq.heappop(h); cnt += 1
                for dr,dc in d:
                    nr,nc = r+dr,c+dc
                    if 0<=nr<m and 0<=nc<n and not vis[nr][nc]:
                        vis[nr][nc]=1; heapq.heappush(h,(g[nr][nc],nr,nc))
            ans[i] = cnt
        return ans
