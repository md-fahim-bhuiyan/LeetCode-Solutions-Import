import heapq

class Solution:
    def minInterval(self, intervals: list[list[int]], queries: list[int]) -> list[int]:
        ans = [-1] * len(queries)
        min_heap = []
        
        intervals.sort()
        sorted_queries = sorted([(q, i) for i, q in enumerate(queries)])
        
        i = 0
        for q_val, q_idx in sorted_queries:
            while i < len(intervals) and intervals[i][0] <= q_val:
                l, r = intervals[i]
                heapq.heappush(min_heap, (r - l + 1, r))
                i += 1
            
            while min_heap and min_heap[0][1] < q_val:
                heapq.heappop(min_heap)
            
            if min_heap:
                ans[q_idx] = min_heap[0][0]
                
        return ans