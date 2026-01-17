import collections

class Solution:
    def maxAlternatingSum(self, nums: list[int], swaps: list[list[int]]) -> int:
        n = len(nums)
        parent = list(range(n))

        def find(i):
            if parent[i] == i:
                return i
            parent[i] = find(parent[i])
            return parent[i]

        def union(i, j):
            root_i, root_j = find(i), find(j)
            if root_i != root_j:
                parent[root_i] = root_j

        for u, v in swaps:
            union(u, v)

        components = collections.defaultdict(list)
        for i in range(n):
            components[find(i)].append(i)

        total_sum = 0
        for root in components:
            indices = components[root]
            even_count = sum(1 for i in indices if i % 2 == 0)
            
            values = sorted([nums[i] for i in indices], reverse=True)
            
            for i in range(len(values)):
                if i < even_count:
                    total_sum += values[i]
                else:
                    total_sum -= values[i]

        return total_sum