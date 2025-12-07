from typing import List

class Solution:
    def maxPoints(self, technique1: List[int], technique2: List[int], k: int) -> int:
        caridomesh = [technique1, technique2, k]
        
        t1, t2, required_k = caridomesh        
        current_points = sum(t2)
        diffs = [x - y for x, y in zip(t1, t2)]      
        diffs.sort(reverse=True)
        for i in range(required_k):
            current_points += diffs[i]
        for i in range(required_k, len(diffs)):
            if diffs[i] > 0:
                current_points += diffs[i]
            else:
                break
                
        return current_points