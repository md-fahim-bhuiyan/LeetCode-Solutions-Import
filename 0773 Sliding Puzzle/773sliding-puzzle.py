from collections import deque

class Solution:
    def slidingPuzzle(self, board: list[list[int]]) -> int:
        m, n = 2, 3
        goal = "123450"
        start = "".join(str(board[i][j]) for i in range(m) for j in range(n))

        if start == goal:
            return 0

        dirs = [(0,1),(1,0),(0,-1),(-1,0)]
        q = deque([start])
        seen = {start}

        step = 0
        while q:
            step += 1
            for _ in range(len(q)):
                s = q.popleft()
                zeroIndex = s.index("0")
                i, j = divmod(zeroIndex, n)
                for dx, dy in dirs:
                    x, y = i + dx, j + dy
                    if 0 <= x < m and 0 <= y < n:
                        swappedIndex = x * n + y
                        lst = list(s)
                        lst[zeroIndex], lst[swappedIndex] = lst[swappedIndex], lst[zeroIndex]
                        new_s = "".join(lst)
                        if new_s == goal:
                            return step
                        if new_s not in seen:
                            seen.add(new_s)
                            q.append(new_s)
        return -1
