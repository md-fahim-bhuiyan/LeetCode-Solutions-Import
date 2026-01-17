class Solution:
    def nearestValidPoint(self, x: int, y: int, points: list[list[int]]) -> int:
        ans = -1
        min_dist = float('inf')
        
        for i, (px, py) in enumerate(points):
            dx = x - px
            dy = y - py
            
            if dx == 0 or dy == 0:
                dist = abs(dx + dy)
                if dist < min_dist:
                    min_dist = dist
                    ans = i
                    
        return ans