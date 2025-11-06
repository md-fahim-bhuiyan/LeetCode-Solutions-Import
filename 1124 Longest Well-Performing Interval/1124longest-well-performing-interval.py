class Solution:
    def longestWPI(self, hours: list[int]) -> int:
        score = [1 if h > 8 else -1 for h in hours]
        prefix_sum = 0
        index_map = {}
        max_len = 0
        
        for i, val in enumerate(score):
            prefix_sum += val
            if prefix_sum > 0:
                max_len = i + 1
            else:
                if prefix_sum not in index_map:
                    index_map[prefix_sum] = i
                if prefix_sum - 1 in index_map:
                    max_len = max(max_len, i - index_map[prefix_sum - 1])
        
        return max_len
