class Solution:
  def waysToReachStair(self, k: int) -> int:
    MAX_JUMP = 29
    ans = 0
    for jump in range(MAX_JUMP + 1):
      down = (1 << jump) - k
      if down < 0 or down > jump + 1:
        continue
      ans += math.comb(jump + 1, down)
    return ans