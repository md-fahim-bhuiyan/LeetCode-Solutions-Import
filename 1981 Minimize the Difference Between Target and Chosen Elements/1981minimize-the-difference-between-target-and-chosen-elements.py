class Solution:
    def minimizeTheDifference(self, mat: list[list[int]], target: int) -> int:
        possible_sums = {0}
        
        for row in mat:
            next_sums = set()
            row_elements = sorted(list(set(row)))
            
            for s in possible_sums:
                for val in row_elements:
                    new_sum = s + val
                    next_sums.add(new_sum)
                    if new_sum > target:
                        break
            possible_sums = next_sums
            
        return min(abs(s - target) for s in possible_sums)