class Solution:
    def countSpecialIntegers(self, nums: list[int]) -> int:
        pos = {}

        for i, x in enumerate(nums):
            pos.setdefault(x, []).append(i)

        ans = 0

        for indices in pos.values():
            if (
                len(indices) == 3
                and indices[1] - indices[0] == indices[2] - indices[1]
            ):
                ans += 1

        return ans