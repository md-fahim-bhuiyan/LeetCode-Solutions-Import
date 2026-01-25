class Solution:
  def minimumAddedCoins(self, coins: list[int], target: int) -> int:
    ans = 0
    i = 0 
    miss = 1 
    coins.sort()
    while miss <= target:
      if i < len(coins) and coins[i] <= miss:
        miss += coins[i]
        i += 1
      else:
        miss += miss
        ans += 1
    return ans