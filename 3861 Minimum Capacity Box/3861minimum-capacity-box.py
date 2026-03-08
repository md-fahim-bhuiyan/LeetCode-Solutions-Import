class Solution:
    def minimumIndex(self, capacity: list[int], itemSize: int) -> int:
        best_index = -1
        min_capacity = float('inf')
        
        for i, cap in enumerate(capacity):
            if cap >= itemSize and cap < min_capacity:
                min_capacity = cap
                best_index = i
                
        return best_index
        