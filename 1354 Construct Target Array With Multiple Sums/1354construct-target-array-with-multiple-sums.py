import heapq

class Solution:
    def isPossible(self, target):
        if len(target) == 1:
            return target[0] == 1

        total = sum(target)
        h = [-x for x in target]
        heapq.heapify(h)

        while True:
            largest = -heapq.heappop(h)
            rest = total - largest

            if largest == 1 or rest == 1:
                return True
            if rest == 0 or largest < rest:
                return False

            new_val = largest % rest
            if new_val == 0:
                return False

            total = rest + new_val
            heapq.heappush(h, -new_val)
