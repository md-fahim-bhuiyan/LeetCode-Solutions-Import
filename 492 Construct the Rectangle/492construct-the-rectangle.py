import math

class Solution:
    def constructRectangle(self, area: int) -> [int]:
        width = int(math.sqrt(area))
        
        while area % width != 0:
            width -= 1
        
        return [area // width, width]
