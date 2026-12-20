class OrderManagementSystem:
    def __init__(self):
        # price: [order_ids]
        self.orders = defaultdict(set)
        # order_id: price_key
        self.orders_map = defaultdict(int)
        # order_type: (order_ids)
        self.order_type = {"buy": set(), "sell": set()}
        
    def addOrder(self, orderId: int, orderType: str, price: int) -> None:
        self.orders[price].add(orderId)
        self.orders_map[orderId] = price
        self.order_type[orderType].add(orderId)

    def modifyOrder(self, orderId: int, newPrice: int) -> None:
        old_price = self.orders_map[orderId]
        self.orders[old_price].discard(orderId)
        self.orders[newPrice].add(orderId)
        self.orders_map[orderId] = newPrice

    def cancelOrder(self, orderId: int) -> None:
        price = self.orders_map[orderId]
        del self.orders_map[orderId]
        self.orders[price].discard(orderId)
        self.order_type["buy"].discard(orderId)
        self.order_type["sell"].discard(orderId)

    def getOrdersAtPrice(self, orderType: str, price: int) -> List[int]:
        return list(self.orders[price] & self.order_type[orderType])