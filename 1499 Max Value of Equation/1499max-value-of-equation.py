from collections import deque

class Solution:
    def findMaxValueOfEquation(self, points, k):
        dq = deque()
        ans = float('-inf')
        for x, y in points:
            while dq and x - dq[0][1] > k:
                dq.popleft()
            if dq:
                ans = max(ans, dq[0][0] + x + y)
            val = y - x
            while dq and dq[-1][0] <= val:
                dq.pop()
            dq.append((val, x))
        return ans
