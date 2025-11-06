import collections
import random
import bisect

class MajorityChecker:

    def __init__(self, arr):
        self.arr = arr
        self.pos = collections.defaultdict(list)
        for i, num in enumerate(arr):
            self.pos[num].append(i)

    def query(self, left: int, right: int, threshold: int) -> int:
        length = right - left + 1
        
        # Randomly pick some elements from the subarray, enough trials
        for _ in range(20):  # 20 trials give high probability
            candidate = self.arr[random.randint(left, right)]
            indices = self.pos[candidate]
            # Count occurrences in [left, right] using binary search
            l = bisect.bisect_left(indices, left)
            r = bisect.bisect_right(indices, right)
            if r - l >= threshold:
                return candidate
        return -1
