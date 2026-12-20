class Solution(object):
    def minOperations(self, nums):
        parent = {}

        def find(x):
            if x not in parent:
                parent[x] = x
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        ans = 0
        n = len(nums)

        for i in range(n // 2):
            x = find(nums[i])
            y = find(nums[n - 1 - i])

            if x != y:
                parent[x] = y
                ans += 1

        return ans