class Solution:
    def weightedSum(self, parent: list[int], nums: list[int]) -> int:
        n = len(parent)
        depth = [-1] * n
        depth[0] = 1
        #initial depth=index 0
        
        def get_depth(node: int) -> int:
            if depth[node] != -1:
                return depth[node]
            depth[node] = get_depth(parent[node]) + 1
            return depth[node]
        
        for i in range(n):
            get_depth(i)
            
        h = max(depth)
        
        total_sum = 0
        for i in range(n):
            total_sum += nums[i] * (h - depth[i] + 1)
            
        return total_sum