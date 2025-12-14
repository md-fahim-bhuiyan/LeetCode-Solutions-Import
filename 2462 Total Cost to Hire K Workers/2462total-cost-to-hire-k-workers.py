import heapq

class Solution:
    def totalCost(self, costs, k, candidates):
        n = len(costs)
        left_heap, right_heap = [], []
        l, r = 0, n - 1

        # fill initial candidates
        for _ in range(candidates):
            if l <= r:
                heapq.heappush(left_heap, (costs[l], l))
                l += 1
        for _ in range(candidates):
            if l <= r:
                heapq.heappush(right_heap, (costs[r], r))
                r -= 1

        total = 0
        for _ in range(k):
            # choose from left or right heap
            if not right_heap or (left_heap and left_heap[0] <= right_heap[0]):
                cost, idx = heapq.heappop(left_heap)
                total += cost
                if l <= r:  # refill left_heap
                    heapq.heappush(left_heap, (costs[l], l))
                    l += 1
            else:
                cost, idx = heapq.heappop(right_heap)
                total += cost
                if l <= r:  # refill right_heap
                    heapq.heappush(right_heap, (costs[r], r))
                    r -= 1

        return total
