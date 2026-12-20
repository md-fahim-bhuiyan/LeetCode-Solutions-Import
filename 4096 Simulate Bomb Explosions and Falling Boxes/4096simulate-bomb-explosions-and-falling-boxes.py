class Solution:
    def finalGrid(self, grid: List[List[str]]) -> List[List[str]]:
        rowCnt = len(grid)
        colCnt = len(grid[0])
        rowCntM1 = rowCnt - 1
        colCntM1 = colCnt - 1
        fullMask = (1 << colCnt) - 1

        # Locate all bombs and boxes and convert them into a bitmask 
        # per row, where a 1-bit indicates a bomb or box in that bit 
        # position index into the grid.  For example, a 1-bit at bit 
        # position 2, indicates that column index 2 had a bomb or box.  
        # Remove all boxes from the grid.
        bombs = [0] * (rowCnt + 1)
        boxes = [0] * (rowCnt + 1)
        for r, row in enumerate(grid):
            for c, ch in enumerate(row):
                if ch == '*':
                    bombs[r] |= (1 << c)
                elif ch == '#':
                    boxes[r] |= (1 << c)
                    row[c] = '-'

        # If no boxes, then the grid is always static, so return grid.
        if all(bx == 0  for bx in boxes):
            return grid
        
        # If no bombs, then pile the boxes at the bottom of the 
        # grid, then done.
        if all(bm == 0  for bm in bombs):
            cMask = 1
            for c in range(colCnt):
                for r in range(rowCnt - sum(msk & cMask != 0  for msk in boxes), rowCnt):
                    grid[r][c] = '#'
                cMask <<= 1
            return grid

        # Perpare to simulate
        explosions = [0] * (rowCnt + 1)
        staticBoxes = [0] * (rowCnt + 1)
        
        topBox = 0
        while boxes[topBox] == 0:  topBox += 1

        # Loop through the simulation, until all boxes have been 
        # destroyed or have reached the bottom.
        while topBox < rowCnt:

            # Locate bombs to explode.
            explodeOr = 0
            for r in range(topBox - 1, rowCnt):
                bm = bombs[r]
                if bm:
                    explode = bm & (boxes[r - 1] | boxes[r + 1] | (boxes[r] >> 1) | (boxes[r] << 1))
                    explosions[r] = explode
                    explodeOr |= explode
                else:
                    explosions[r] = 0
            
            # Do the explosions and destroy adjacent boxes.
            if explodeOr:
                for r in range(topBox - 1, rowCnt):
                    explode = explosions[r]
                    if explode:
                        explodeMask = (explode | (explode << 1) | (explode >> 1)) ^ fullMask
                        boxes[r] &= explodeMask
                        boxes[r - 1] &= explodeMask
                        boxes[r + 1] &= explodeMask
                
            # Have gravity move the boxes down one level.  
            # Pile up static boxes at the bottom of the grid.
            change = False
            for r in range(rowCntM1, topBox, -1):
                a = boxes[r - 1]
                b = boxes[r]
                boxes[r - 1] = aNext = a & b
                boxes[r] = bNext = b | (a & ~b)
                if a != aNext or b != bNext:  change = True
            if not change:
                break

            # Find the new top row for the boxes.  Skip rows 
            # without any boxes.
            while topBox < rowCnt and boxes[topBox] == 0:
                topBox += 1

        # Put static boxes into the grid as '#' characters.
        for r in range(topBox - 1, rowCnt):
            staticBoxes = boxes[r]
            col = 0
            while staticBoxes:
                if staticBoxes & 1:  grid[r][col] = '#'
                staticBoxes >>= 1
                col += 1

        return grid