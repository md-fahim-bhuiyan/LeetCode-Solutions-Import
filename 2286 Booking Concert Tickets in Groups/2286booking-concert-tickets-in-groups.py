class SegmentTreeNode:
    def __init__(self, lo, hi, left=None, right=None, mx=0, total_sum=0):
        self.lo = lo
        self.hi = hi
        self.left = left
        self.right = right
        self.mx = mx
        self.sum = total_sum

class SegmentTree:
    def __init__(self, n, m):
        self.m = m
        self.root = self._build(0, n - 1)

    def _build(self, l, r):
        if l == r:
            # mx and sum are both m initially (all seats available)
            return SegmentTreeNode(l, r, mx=self.m, total_sum=self.m)
        
        mid = (l + r) // 2
        left_node = self._build(l, mid)
        right_node = self._build(mid + 1, r)
        
        return SegmentTreeNode(
            l, r, 
            left_node, 
            right_node, 
            max(left_node.mx, right_node.mx), 
            left_node.sum + right_node.sum
        )

    def max_range(self, k, max_row):
        return self._max_range_recursive(self.root, k, max_row)

    def _max_range_recursive(self, node, k, max_row):
        # Leaf node check
        if node.lo == node.hi:
            if node.sum < k or node.lo > max_row:
                return []
            return [node.lo, self.m - node.sum] # [row, col_index]

        # Greedily search the left subtree if it has enough contiguous space
        if node.left.mx >= k:
            return self._max_range_recursive(node.left, k, max_row)
        
        # Otherwise, if the left didn't work and the right is within max_row
        if node.right and node.right.lo <= max_row and node.right.mx >= k:
            return self._max_range_recursive(node.right, k, max_row)
            
        return []

    def sum_range(self, max_row):
        return self._sum_range_recursive(self.root, 0, max_row)

    def _sum_range_recursive(self, node, i, j):
        if node.lo == i and node.hi == j:
            return node.sum
        
        mid = (node.lo + node.hi) // 2
        if j <= mid:
            return self._sum_range_recursive(node.left, i, j)
        if i > mid:
            return self._sum_range_recursive(node.right, i, j)
        
        return (self._sum_range_recursive(node.left, i, mid) + 
                self._sum_range_recursive(node.right, mid + 1, j))

    def subtract(self, row, k):
        self._subtract_recursive(self.root, row, k)

    def _subtract_recursive(self, node, row, k):
        if node.lo == node.hi and node.hi == row:
            node.mx -= k
            node.sum -= k
            return
        
        mid = (node.lo + node.hi) // 2
        if row <= mid:
            self._subtract_recursive(node.left, row, k)
        else:
            self._subtract_recursive(node.right, row, k)
            
        node.mx = max(node.left.mx, node.right.mx)
        node.sum = node.left.sum + node.right.sum

class BookMyShow:
    def __init__(self, n: int, m: int):
        self.tree = SegmentTree(n, m)
        self.seats = [m] * n
        self.min_vacant_row = 0

    def gather(self, k: int, maxRow: int) -> list[int]:
        res = self.tree.max_range(k, maxRow)
        if res:
            row = res[0]
            self.tree.subtract(row, k)
            self.seats[row] -= k
        return res

    def scatter(self, k: int, maxRow: int) -> bool:
        if self.tree.sum_range(maxRow) < k:
            return False

        while k > 0:
            available_in_row = self.seats[self.min_vacant_row]
            if available_in_row >= k:
                self.tree.subtract(self.min_vacant_row, k)
                self.seats[self.min_vacant_row] -= k
                k = 0
            else:
                self.tree.subtract(self.min_vacant_row, available_in_row)
                k -= available_in_row
                self.seats[self.min_vacant_row] = 0
                self.min_vacant_row += 1
        
        return True