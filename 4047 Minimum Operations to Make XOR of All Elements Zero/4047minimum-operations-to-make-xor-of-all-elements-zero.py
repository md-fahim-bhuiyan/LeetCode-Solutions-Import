from collections import deque


class Solution:
    def minOperations(self, nums: list[int]) -> int:
        total = 0
        for value in nums:
            total ^= value

        if total == 0:
            return 0

        values = set(nums)
        if len(values) == 1:
            return -1
        if total in values:
            return 1

        limit = 1 << max(values).bit_length()
        distance = [-1] * limit
        distance[0] = 0
        queue = deque([0])
        values = list(values)

        while queue:
            current = queue.popleft()
            steps = distance[current] + 1

            for value in values:
                nxt = current ^ value
                if distance[nxt] != -1:
                    continue
                if nxt == total:
                    # Removing every original element leaves no nonempty dependency.
                    return steps if steps < len(nums) else -1
                distance[nxt] = steps
                queue.append(nxt)

        return -1