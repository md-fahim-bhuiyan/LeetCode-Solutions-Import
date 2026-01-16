import heapq

class Solution:
    def kthLargestValue(self, matrix: list[list[int]], k: int) -> int:
        m, n = len(matrix), len(matrix[0])
        xors = [[0] * (n + 1) for _ in range(m + 1)]
        min_heap = []
        
        for i in range(1, m + 1):
            for j in range(1, n + 1):
                xors[i][j] = (xors[i - 1][j] ^ 
                             xors[i][j - 1] ^ 
                             xors[i - 1][j - 1] ^ 
                             matrix[i - 1][j - 1])
                
                heapq.heappush(min_heap, xors[i][j])
                if len(min_heap) > k:
                    heapq.heappop(min_heap)
                    
        return min_heap[0]