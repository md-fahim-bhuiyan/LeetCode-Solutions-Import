#copy paste 

from typing import List
from collections import deque

class Solution:
    def minimumMoves(self, grid: List[List[int]]) -> int:
        n = len(grid)
        # state: (row, col, orientation), orientation: 0 = horizontal, 1 = vertical
        start = (0, 0, 0)
        target = (n-1, n-2, 0)  # horizontal at bottom-right
        
        visited = set()
        visited.add(start)
        
        queue = deque([(start, 0)])  # (state, moves)
        
        while queue:
            (r, c, orient), moves = queue.popleft()
            
            # check if target reached
            if (r, c, orient) == target:
                return moves
            
            # Move right
            if orient == 0:  # horizontal
                if c + 2 < n and grid[r][c+2] == 0:
                    new_state = (r, c+1, 0)
                    if new_state not in visited:
                        visited.add(new_state)
                        queue.append((new_state, moves+1))
            else:  # vertical
                if c + 1 < n and grid[r][c+1] == 0 and grid[r+1][c+1] == 0:
                    new_state = (r, c+1, 1)
                    if new_state not in visited:
                        visited.add(new_state)
                        queue.append((new_state, moves+1))
            
            # Move down
            if orient == 0:  # horizontal
                if r + 1 < n and grid[r+1][c] == 0 and grid[r+1][c+1] == 0:
                    new_state = (r+1, c, 0)
                    if new_state not in visited:
                        visited.add(new_state)
                        queue.append((new_state, moves+1))
            else:  # vertical
                if r + 2 < n and grid[r+2][c] == 0:
                    new_state = (r+1, c, 1)
                    if new_state not in visited:
                        visited.add(new_state)
                        queue.append((new_state, moves+1))
            
            # Rotate
            if orient == 0:  # horizontal → vertical
                if r + 1 < n and grid[r+1][c] == 0 and grid[r+1][c+1] == 0:
                    new_state = (r, c, 1)
                    if new_state not in visited:
                        visited.add(new_state)
                        queue.append((new_state, moves+1))
            else:  # vertical → horizontal
                if c + 1 < n and grid[r][c+1] == 0 and grid[r+1][c+1] == 0:
                    new_state = (r, c, 0)
                    if new_state not in visited:
                        visited.add(new_state)
                        queue.append((new_state, moves+1))
        
        return -1
   