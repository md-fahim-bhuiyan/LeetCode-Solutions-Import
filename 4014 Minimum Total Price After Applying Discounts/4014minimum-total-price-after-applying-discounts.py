class Solution:
    def minPrice(self, prices: list[int], discounts: list[int]) -> float:
        prices.sort(reverse=True)
        #initial reverse
        discounts.sort(reverse=True)
        total = 0.0
        for i, price in enumerate(prices):
            if i < len(discounts):
                total += price * (100 - discounts[i]) / 100
            else:
                total += price
        return total