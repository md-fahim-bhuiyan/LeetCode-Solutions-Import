import heapq

class SmallestInfiniteSet:
    def __init__(self):
        self.curr = 1              # next smallest number if heap is empty
        self.heap = []             # min-heap to store numbers added back
        self.added = set()         # track numbers in the heap

    def popSmallest(self) -> int:
        if self.heap:
            smallest = heapq.heappop(self.heap)
            self.added.remove(smallest)
            return smallest
        else:
            self.curr += 1
            return self.curr - 1

    def addBack(self, num: int) -> None:
        if num < self.curr and num not in self.added:
            heapq.heappush(self.heap, num)
            self.added.add(num)
