from typing import List
from collections import defaultdict

class Solution:
    def largestValsFromLabels(self, values: List[int], labels: List[int], numWanted: int, useLimit: int) -> int:
        n = len(values)
        ans = 0
        items = [(values[i], labels[i]) for i in range(n)]
        labels_used = defaultdict(int)

        # sort by value descending
        items.sort(key=lambda x: x[0], reverse=True)

        for value, label in items:
            if labels_used[label] < useLimit:
                ans += value
                labels_used[label] += 1
                numWanted -= 1
                if numWanted == 0:
                    break

        return ans
