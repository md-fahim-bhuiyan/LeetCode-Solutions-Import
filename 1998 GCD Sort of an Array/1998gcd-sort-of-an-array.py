from typing import List

class Solution:
    def gcdSort(self, nums: List[int]) -> bool:
        m = max(nums)

        parent = list(range(m + 1))

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        def union(x, y):
            px, py = find(x), find(y)
            if px != py:
                parent[px] = py

        # Union each number with its prime factors
        for num in nums:
            x = num
            d = 2
            while d * d <= x:
                if x % d == 0:
                    union(num, d)
                    while x % d == 0:
                        x //= d
                d += 1
            if x > 1:
                union(num, x)

        sorted_nums = sorted(nums)

        for a, b in zip(nums, sorted_nums):
            if find(a) != find(b):
                return False

        return True