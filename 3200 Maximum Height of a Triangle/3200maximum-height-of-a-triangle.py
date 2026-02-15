class Solution:
  def maxHeightOfTriangle(self, red: int, blue: int) -> int:
    return max(self._maxHeight(red, blue),
               self._maxHeight(blue, red))
  def _maxHeight(self, n1: int, n2: int) -> int:
    oddHeight = math.isqrt(4 * n1) - 1
    evenHeight = math.isqrt(4 * n2 + 1) - 1
    return min(oddHeight, evenHeight) + (1 if abs(oddHeight - evenHeight) >= 1
                                         else 0)