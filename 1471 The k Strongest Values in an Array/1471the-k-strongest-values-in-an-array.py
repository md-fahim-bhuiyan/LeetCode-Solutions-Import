from typing import List

class Solution:
    def getStrongest(self, arr: List[int], k: int) -> List[int]:
        # Step 1: Sort array and find the median
        arr.sort()
        n = len(arr)
        median = arr[(n - 1) // 2]
        
        # Step 2: Sort by strength: first by |x - median| descending, then by value descending
        arr.sort(key=lambda x: (abs(x - median), x), reverse=True)
        
        # Step 3: Return first k strongest elements
        return arr[:k]

# Example usage
sol = Solution()
print(sol.getStrongest([1,2,3,4,5], 2))  # Output: [5,1]
print(sol.getStrongest([1,1,3,5,5], 2))  # Output: [5,5]
print(sol.getStrongest([6,7,11,7,6,8], 5))  # Output: [11,8,6,6,7]
