import heapq

class Solution:
    def minSelection(self, availableIntervals: list[list[int]],
                     targetIntervals: list[list[int]]) -> int:

        availableIntervals.sort()
        targetIntervals.sort()

        # Merge overlapping or touching target intervals.
        merged = []
        for l, r in targetIntervals:
            if merged and l <= merged[-1][1]:
                merged[-1][1] = max(merged[-1][1], r)
            else:
                merged.append([l, r])

        # Max-heap of right endpoints of available intervals.
        heap = []
        i = 0
        covered = float('-inf')
        ans = 0

        for left, right in merged:
            # If the previous interval doesn't reach this target,
            # start covering from its left endpoint.
            if covered < left:
                pos = left

                while i < len(availableIntervals) and availableIntervals[i][0] <= pos:
                    heapq.heappush(heap, -availableIntervals[i][1])
                    i += 1

                while heap and -heap[0] < pos:
                    heapq.heappop(heap)

                if not heap:
                    return -1

                covered = -heapq.heappop(heap)
                ans += 1

            # Extend coverage until the entire target is covered.
            while covered < right:
                pos = covered

                while i < len(availableIntervals) and availableIntervals[i][0] <= pos:
                    heapq.heappush(heap, -availableIntervals[i][1])
                    i += 1

                while heap and -heap[0] <= pos:
                    heapq.heappop(heap)

                if not heap:
                    return -1

                covered = -heapq.heappop(heap)
                ans += 1

        return ans