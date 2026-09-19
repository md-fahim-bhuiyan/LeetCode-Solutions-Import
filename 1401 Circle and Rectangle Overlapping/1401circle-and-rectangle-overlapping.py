class Solution:
    def checkOverlap(self, radius: int, x_center: int, y_center: int, x1: int, y1: int, x2: int, y2: int) -> bool:
        def clamp(center: int, mn: int, mx: int) -> int:
            return max(mn, min(mx, center))
        closestX = clamp(x_center, x1, x2)
        closestY = clamp(y_center, y1, y2)
        distanceX = x_center - closestX
        distanceY = y_center - closestY
        return (distanceX * distanceX) + (distanceY * distanceY) <= (radius * radius)
