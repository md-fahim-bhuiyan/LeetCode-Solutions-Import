import heapq
from collections import defaultdict

class AuctionSystem:

    def __init__(self):
        self.curr = defaultdict(dict)
        self.pq = defaultdict(list)

    def addBid(self, u: int, i: int, a: int) -> None:
        self.curr[i][u] = a
        heapq.heappush(self.pq[i], (-a, -u))

    def updateBid(self, u: int, i: int, a: int) -> None:
        self.curr[i][u] = a
        heapq.heappush(self.pq[i], (-a, -u))

    def removeBid(self, u: int, i: int) -> None:
        del self.curr[i][u]

    def getHighestBidder(self, i: int) -> int:
        h = self.pq[i]
        while h:
            val, usr = h[0]
            if -usr in self.curr[i] and self.curr[i][-usr] == -val:
                return -usr
            heapq.heappop(h)
        return -1