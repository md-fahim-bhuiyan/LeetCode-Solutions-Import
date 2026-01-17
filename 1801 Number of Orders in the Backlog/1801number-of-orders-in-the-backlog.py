import heapq

class Solution:
    def getNumberOfBacklogOrders(self, orders: list[list[int]]) -> int:
        MOD = 1_000_000_007
        buys = []
        sells = []

        for price, amount, order_type in orders:
            if order_type == 0:
                while amount > 0 and sells and sells[0][0] <= price:
                    sell_price, sell_amount = heapq.heappop(sells)
                    match = min(amount, sell_amount)
                    amount -= match
                    sell_amount -= match
                    if sell_amount > 0:
                        heapq.heappush(sells, [sell_price, sell_amount])
                if amount > 0:
                    heapq.heappush(buys, [-price, amount])
            else:
                while amount > 0 and buys and -buys[0][0] >= price:
                    buy_price_neg, buy_amount = heapq.heappop(buys)
                    match = min(amount, buy_amount)
                    amount -= match
                    buy_amount -= match
                    if buy_amount > 0:
                        heapq.heappush(buys, [buy_price_neg, buy_amount])
                if amount > 0:
                    heapq.heappush(sells, [price, amount])

        total_backlog = sum(amount for _, amount in buys) + sum(amount for _, amount in sells)
        return total_backlog % MOD