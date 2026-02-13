from collections import deque

class Solution:
    def minMoves(self, sx: int, sy: int, tx: int, ty: int) -> int:
        if sx == tx and sy == ty:
            return 0
        if sx == 0 and sy == 0:
            return -1
        q = deque([(tx, ty, 0)])
        seen = {(tx, ty)}
        while q:
            x, y, d = q.popleft()
            if x == sx and y == sy:
                return d
            if x < sx or y < sy:
                continue
            if x == y:
                for nx, ny in ((x, 0), (0, y)):
                    if (nx, ny) not in seen:
                        seen.add((nx, ny))
                        q.append((nx, ny, d + 1))
            elif x > y:
                diff = x - y
                if diff <= y and (diff, y) not in seen:
                    seen.add((diff, y))
                    q.append((diff, y, d + 1))
                if x % 2 == 0:
                    half = x // 2
                    if half >= y and (half, y) not in seen:
                        seen.add((half, y))
                        q.append((half, y, d + 1))
            else:
                diff = y - x
                if diff <= x and (x, diff) not in seen:
                    seen.add((x, diff))
                    q.append((x, diff, d + 1))
                if y % 2 == 0:
                    half = y // 2
                    if half >= x and (x, half) not in seen:
                        seen.add((x, half))
                        q.append((x, half, d + 1))
        return -1