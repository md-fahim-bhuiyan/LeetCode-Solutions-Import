import heapq

class ExamRoom:

    def __init__(self, n):
        self.n = n
        self.heap = []  # max-heap storing (-dist, l, r)
        self.left = {}  # maps right end -> left end
        self.right = {} # maps left end -> right end

        # initially whole room is empty interval [0, n-1]
        self._add_interval(0, n - 1)

    def _distance(self, l, r):
        if l == 0 or r == self.n - 1:
            return r - l
        return (r - l) // 2

    def _add_interval(self, l, r):
        if l > r:
            return
        dist = self._distance(l, r)
        heapq.heappush(self.heap, (-dist, l, r))
        self.left[r] = l
        self.right[l] = r

    def seat(self):
        while True:
            dist, l, r = heapq.heappop(self.heap)
            dist = -dist
            
            # skip invalid intervals
            if self.left.get(r) == l and self.right.get(l) == r:
                break

        # choose seat
        if l == 0:
            seat = 0
        elif r == self.n - 1:
            seat = self.n - 1
        else:
            seat = l + (r - l) // 2

        # remove old interval
        del self.left[r]
        del self.right[l]

        # add new intervals
        self._add_interval(l, seat - 1)
        self._add_interval(seat + 1, r)

        return seat

    def leave(self, p):
        # find left interval: something ends at p-1
        l = p
        if p - 1 in self.left:
            l = self.left[p - 1]
            r1 = p - 1
            # remove this interval
            del self.left[r1]
            del self.right[l]

        # find right interval: something starts at p+1
        r = p
        if p + 1 in self.right:
            r = self.right[p + 1]
            l2 = p + 1
            # remove this interval
            del self.left[r]
            del self.right[l2]

        # merged interval is [l, r]
        self._add_interval(l, r)
