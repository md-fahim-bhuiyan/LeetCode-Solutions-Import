from typing import List
from collections import deque

class Solution:
    def generateSchedule(self, n: int) -> List[List[int]]:
        if n < 5:
            return []
        matches = []
        for i in range(n):
            for j in range( i + 1, n):
                matches.append([i, j])
        matches += [[b, a] for a, b in matches]

        total = len(matches)
        remaining = set(range(total))
        rem_count = [0] * n
        for a, b in matches:
            rem_count[a] +=1
            rem_count[b] +=1

        last_played = [-10]* n
        schedule: List[List[int]] = []

        for day in range(total):
            candidates = [
                idx for idx in remaining
                if last_played[matches[idx][0]] != day -1
                and last_played[matches[idx][1]] != day -1
            ]

            if not candidates:
                return []

            def score(idx):
                a, b = matches[idx]
                return(
                    rem_count[a] + rem_count[b],
                    max(rem_count[a], rem_count[b]),
                    -min(a,b)
                )
        
            best = max(candidates, key=score)
            a, b = matches[best]
            schedule.append([a, b])
            remaining.remove(best)
            rem_count[a] -= 1
            rem_count[b] -= 1
            last_played[a] = day
            last_played[b] = day
        return schedule