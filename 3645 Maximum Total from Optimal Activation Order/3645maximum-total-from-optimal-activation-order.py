class Solution:
    def maxTotal(self, val: List[int], lim: List[int]) -> int:
        g, c, t, q = defaultdict(list), 0, 0, deque()
        for v, l in zip(val, lim):
            heapq.heappush(g[l], -v)
        for l in sorted(g):
            tk, h = 0, g[l]
            while h and c < l:
                if q and q[0][0] == c:
                    c -= q[0][1]
                    q.popleft()
                c += 1
                tk += 1
                t += -heapq.heappop(h)
            if c == l:
                c = 0
            elif tk > 0:
                q.append((l, tk))
        return t