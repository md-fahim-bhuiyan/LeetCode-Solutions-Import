class Solution:
  def maxUpgrades(  self,  count: list[int],  upgrade: list[int],  sell: list[int],  money: list[int],  ) -> list[int]:

    return [min(c, (m + c * s) // (s + u))
            for c, u, s, m in zip(count, upgrade, sell, money)]