class Solution:
    def rearrangeArray(self, nums: list[int]) -> list[int]:
        seen = Counter()
        order = []
        for x in nums:
            order.append((seen[x], x))
            seen[x] += 1
        return [x for _, x in sorted(order)]