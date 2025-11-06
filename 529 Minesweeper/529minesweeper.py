from collections import deque

class Solution:
    def updateBoard(self, board: list[list[str]], click: list[int]) -> list[list[str]]:
        m, n = len(board), len(board[0])
        r, c = click
        dirs = [(-1,-1), (-1,0), (-1,1), (0,-1), (0,1), (1,-1), (1,0), (1,1)]

        if board[r][c] == 'M':
            board[r][c] = 'X'
            return board
        
        q = deque([(r, c)])
        while q:
            x, y = q.popleft()
            if board[x][y] != 'E':
                continue
            cnt = sum(
                1 for dx, dy in dirs
                if 0 <= x+dx < m and 0 <= y+dy < n and board[x+dx][y+dy] == 'M'
            )
            if cnt > 0:
                board[x][y] = str(cnt)
            else:
                board[x][y] = 'B'
                for dx, dy in dirs:
                    nx, ny = x + dx, y + dy
                    if 0 <= nx < m and 0 <= ny < n and board[nx][ny] == 'E':
                        q.append((nx, ny))
        return board
