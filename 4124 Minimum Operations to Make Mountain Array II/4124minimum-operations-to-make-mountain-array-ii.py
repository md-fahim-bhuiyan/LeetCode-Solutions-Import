from heapq import heappush, heapreplace


class Solution:
    def minOperations(self, nums: list[int]) -> int:
        n = len(nums)
        if n < 3:
            return -1
        if n == 3:
            peak = max(nums[1], min(nums[0], nums[2]) + 1)
            return (
                peak - nums[1]
                + max(0, nums[0] - peak + 1)
                + max(0, nums[2] - peak + 1)
            )

        prefix_cost = [0] * (n - 2)
        fixed_endpoint = [None] * (n - 2)
        heap = []
        cost = 0

        for i in range(n - 2):
            value = nums[i] - i
            upper = max(value, -heap[0]) if heap else value

            if heap and -heap[0] > value:
                cost += -heap[0] - value
                heapreplace(heap, -value)
            heappush(heap, -value)

            prefix_cost[i] = cost
            if -heap[0] == upper:
                fixed_endpoint[i] = upper + i

        heap = []
        cost = 0
        answer = float("inf")

        for j in range(n - 2):
            value = nums[n - 1 - j] - j
            upper = max(value, -heap[0]) if heap else value

            if heap and -heap[0] > value:
                cost += -heap[0] - value
                heapreplace(heap, -value)
            heappush(heap, -value)

            if j == 0:
                continue

            split = n - j - 2
            candidate = prefix_cost[split] + cost

            # Equal, uniquely optimal endpoints need one extra operation.
            if -heap[0] == upper and fixed_endpoint[split] == upper + j:
                candidate += 1

            if candidate < answer:
                answer = candidate
                if answer == 0:
                    return 0

        return answer