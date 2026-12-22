
from collections import deque

class Solution:
    def maxScore(self, events: list[list[int]], transitionCost: list[list[int]], decay: list[int]) -> int:
        n = len(events)

        dp = events[0][:]
        pref = events[0][:]

        hull = [deque() for _ in range(3)]

        def add(q, m, b):
            # Remove inferior lines with equal slopes.
            while q and q[-1][0] == m:
                if q[-1][1] >= b:
                    return
                q.pop()

            # Remove redundant lines.
            while len(q) >= 2:
                m1, b1 = q[-2]
                m2, b2 = q[-1]

                if (b1 - b2) * (m - m2) >= (b2 - b) * (m2 - m1):
                    q.pop()
                else:
                    break

            q.append((m, b))

        def query(q, x):
            while len(q) >= 2:
                m1, b1 = q[0]
                m2, b2 = q[1]

                if m1 * x + b1 <= m2 * x + b2:
                    q.popleft()
                else:
                    break

            m, b = q[0]
            return m * x + b

        # Initial run starts at step 0.
        for s in range(3):
            add(hull[s], 0, 0)

        for i in range(1, n):
            ndp = [0] * 3

            # Update prefix sums.
            for s in range(3):
                pref[s] += events[i][s]

            for s in range(3):
                d = decay[s]

                # Start a new run at step i by switching.
                start = max(
                    dp[p] - transitionCost[p][s]
                    for p in range(3) if p != s
                ) + events[i][s]

                # Add the new run as a line.
                m = d * i
                b = start - pref[s] - d * i * (i - 1) // 2

                add(hull[s], m, b)

                # Continue an existing run.
                stay = (
                    pref[s]
                    - d * i * (i + 1) // 2
                    + query(hull[s], i)
                )

                ndp[s] = max(start, stay)

            dp = ndp

        return max(dp)
