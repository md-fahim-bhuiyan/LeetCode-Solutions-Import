from typing import List

class Solution:
    def generate(self, numRows: int) -> List[List[int]]:
        if numRows == 0:
            return []
        
        triangle = [[1]]
        
        for r in range(1, numRows):
            prev = triangle[-1]
            row = [1]
            for i in range(1, r):
                row.append(prev[i-1] + prev[i])
            row.append(1)
            triangle.append(row)
        
        return triangle
