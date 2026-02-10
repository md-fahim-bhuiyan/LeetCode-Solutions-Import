class Solution:
  def longestString(self, x: int, y: int, z: int) -> int:
    mn = min(x, y)
    if x == y:
      return (mn * 2 + z) * 2
    return (mn * 2 + 1 + z) * 2