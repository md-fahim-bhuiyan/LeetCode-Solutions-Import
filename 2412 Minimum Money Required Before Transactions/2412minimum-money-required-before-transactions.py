class Solution:
  def minimumMoney(self, transactions: list[list[int]]) -> int:
    ans = 0
    losses = 0
    for cost, cashback in transactions:
      losses += max(0, cost - cashback)
    for cost, cashback in transactions:
      if cost > cashback:
        ans = max(ans, losses + cashback)
      else:
        ans = max(ans, losses + cost)
    return ans