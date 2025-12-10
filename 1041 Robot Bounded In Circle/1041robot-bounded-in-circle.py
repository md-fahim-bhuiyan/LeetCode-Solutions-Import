class Solution:
    def isRobotBounded(self, instructions: str) -> bool:
        # North, East, South, West
        directions = [(0,1), (1,0), (0,-1), (-1,0)]
        x = y = 0
        dir_idx = 0  # initially facing North

        for instr in instructions:
            if instr == 'G':
                dx, dy = directions[dir_idx]
                x += dx
                y += dy
            elif instr == 'L':
                dir_idx = (dir_idx - 1) % 4
            else:  # 'R'
                dir_idx = (dir_idx + 1) % 4

        # If back at origin or not facing north, it is bounded
        return (x == 0 and y == 0) or dir_idx != 0
