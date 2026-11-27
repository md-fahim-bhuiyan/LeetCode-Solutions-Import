from typing import List


class Solution:
    def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:
        n = len(items)
        div_count = [0] * n

        for i in range(n):
            fi = items[i][0]
            cnt = 0
            for j in range(n):
                if i != j and items[j][0] % fi == 0:
                    cnt += 1
            div_count[i] = cnt

        dp = [0] * (budget + 1)

        # 1. First copy of each item (0/1 transition)
        for i in range(n):
            price = items[i][1]
            gain = 1 + div_count[i]
            for b in range(budget, price - 1, -1):
                if dp[b - price] + gain > dp[b]:
                    dp[b] = dp[b - price] + gain

        # 2. Additional copies of any item (unbounded transition)
        for i in range(n):
            price = items[i][1]
            for b in range(price, budget + 1):
                if dp[b - price] + 1 > dp[b]:
                    dp[b] = dp[b - price] + 1

        return max(dp)