import bisect

class SegmentTree:
    def __init__(self, xs: list[int]):
        self.xs = xs
        self.n = len(xs) - 1
        # Python lists serve as our vectors
        self.covered_count = [0] * (4 * self.n)
        self.covered_width = [0] * (4 * self.n)

    def add(self, i: int, j: int, val: int):
        self._add(0, 0, self.n - 1, i, j, val)

    def get_covered_width(self) -> int:
        return self.covered_width[0]

    def _add(self, tree_index: int, lo: int, hi: int, i: int, j: int, val: int):
        # Range check using the coordinate values (xs)
        if j <= self.xs[lo] or self.xs[hi + 1] <= i:
            return
        
        if i <= self.xs[lo] and self.xs[hi + 1] <= j:
            self.covered_count[tree_index] += val
        else:
            mid = (lo + hi) // 2
            self._add(2 * tree_index + 1, lo, mid, i, j, val)
            self._add(2 * tree_index + 2, mid + 1, hi, i, j, val)

        # Update logic for the current node's covered width
        if self.covered_count[tree_index] > 0:
            self.covered_width[tree_index] = self.xs[hi + 1] - self.xs[lo]
        elif lo == hi:
            self.covered_width[tree_index] = 0
        else:
            self.covered_width[tree_index] = (self.covered_width[2 * tree_index + 1] + 
                                              self.covered_width[2 * tree_index + 2])

class Solution:
    def separateSquares(self, squares: list[list[int]]) -> float:
        events = []  # List of (y, delta, xl, xr)
        xs_set = set()

        for x, y, l in squares:
            events.append((y, 1, x, x + l))
            events.append((y + l, -1, x, x + l))
            xs_set.add(x)
            xs_set.add(x + l)

        # Sort events by Y coordinate
        events.sort()
        sorted_xs = sorted(list(xs_set))

        total_area = self._get_area(events, sorted_xs)
        half_area = total_area / 2.0
        
        current_area = 0.0
        prev_y = 0
        tree = SegmentTree(sorted_xs)

        for y, delta, xl, xr in events:
            covered_width = tree.get_covered_width()
            area_gain = covered_width * (y - prev_y)
            
            # If adding this slab exceeds half area, the target Y is within this slab
            if current_area + area_gain >= half_area:
                return prev_y + (half_area - current_area) / covered_width
            
            current_area += area_gain
            tree.add(xl, xr, delta)
            prev_y = y

        return 0.0

    def _get_area(self, events: list, xs: list[int]) -> int:
        total_area = 0
        prev_y = 0
        tree = SegmentTree(xs)
        for y, delta, xl, xr in events:
            total_area += tree.get_covered_width() * (y - prev_y)
            tree.add(xl, xr, delta)
            prev_y = y
        return total_area