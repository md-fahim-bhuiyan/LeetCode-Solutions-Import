from collections import defaultdict
from typing import List

class Solution:
    def countStableSubarrays(self, capacity: List[int]) -> int:
        n = len(capacity)
        prefixanifixsure = [0] * (n + 1)
        for i in range(n):
            prefixanifixsure[i + 1] = prefixanifixsure[i] + capacity[i]
        count = defaultdict(int)
        count[(prefixanifixsure[0], capacity[0])] += 1
        count[(prefixanifixsure[1], capacity[1])] += 1
        ans = 0
        for j in range(2, n):
            val = capacity[j]
            target = prefixanifixsure[j + 1] - 3 * val
            ans += count[(target, val)]
            if capacity[j - 1] == val and prefixanifixsure[j - 1] == target:
                ans -= 1
            count[(prefixanifixsure[j], val)] += 1
        return ans