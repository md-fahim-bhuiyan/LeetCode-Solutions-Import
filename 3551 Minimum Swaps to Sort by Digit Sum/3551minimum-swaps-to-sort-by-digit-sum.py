class Solution:
    def minSwaps(self, nums: List[int]) -> int:
        def digit_sum(n):
            return sum(int(ch) for ch in str(n))
        n = len(nums)
        indexed_nums = [(nums[i], i) for i in range(n)]
        indexed_nums.sort(key=lambda x: (digit_sum(x[0]), x[0]))
        visited = [False] * n
        swaps = 0
        for i in range(n):
            if visited[i] or indexed_nums[i][1] == i:
                continue
            cycle_length = 0
            curr = i
            while not visited[curr]:
                visited[curr] = True
                curr = indexed_nums[curr][1]
                cycle_length += 1
            if cycle_length > 1:
                swaps += (cycle_length - 1)
        return swaps