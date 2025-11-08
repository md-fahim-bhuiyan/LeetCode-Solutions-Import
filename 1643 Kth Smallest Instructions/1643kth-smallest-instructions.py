class Solution:
  def kthSmallestPath(self, destination: list[int], k: int) -> str:
    ans = []
    v, h = destination

    for _ in range(h + v):
      availableRank = math.comb(h + v - 1, v)
      if availableRank >= k:  
        ans.append('H')
        h -= 1
      else:  
        k -= availableRank
        ans.append('V')
        v -= 1

    return ''.join(ans)