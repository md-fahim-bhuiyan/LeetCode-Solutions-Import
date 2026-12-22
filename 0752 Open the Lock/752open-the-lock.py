from collections import deque

class Solution:
    def openLock(self, deadends: list[str], target: str) -> int:
        dead, q, vis = set(deadends), deque([('0000', 0)]), {'0000'}
        if '0000' in dead: return -1
        while q:
            s, d = q.popleft()
            if s == target: return d
            for i in range(4):
                for move in (-1, 1):
                    nxt = s[:i] + str((int(s[i]) + move) % 10) + s[i+1:]
                    if nxt not in vis and nxt not in dead:
                        vis.add(nxt)
                        q.append((nxt, d + 1))
        return -1
