from typing import List
from collections import defaultdict, deque

class Solution:
    def minArrivalsToDiscard(self, arrivals: List[int], w: int, m: int) -> int:
        type_days = defaultdict(deque)
        discards =0

        left =0
        
        for day,  item in enumerate(arrivals, start =1):
            while type_days[item] and type_days[item][0] <= day -w:
                type_days[item].popleft()

            if len(type_days[item]) < m:
                type_days[item].append(day)

            else:
                discards += 1
        return discards
        