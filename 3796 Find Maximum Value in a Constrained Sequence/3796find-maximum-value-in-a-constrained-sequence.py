class Solution:
    def findMaxVal(self, n: int, restrictions: List[List[int]], diff: List[int]) -> int:
        a = [float('inf')] * n
        a[0] = 0
        
        for idx, val in restrictions:
            a[idx] = min(a[idx], val)
            
        for i in range(n - 1):
            if a[i + 1] > a[i] + diff[i]:
                a[i + 1] = a[i] + diff[i]
                
        for i in range(n - 2, -1, -1):
            if a[i] > a[i + 1] + diff[i]:
                a[i] = a[i + 1] + diff[i]
                
        return max(a)