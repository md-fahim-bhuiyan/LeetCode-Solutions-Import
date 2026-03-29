class Solution:
    def minAbsoluteDifference(self, nums: list[int]) -> int:
        last_one = -1
        last_two = -1
        best = 10**9

        for i in range(len(nums)):
            if nums[i] == 1:
                last_one = i
                if last_two != -1:
                    gap = i - last_two
                    if gap < best:
                        best = gap
            elif nums[i] == 2:
                last_two = i
                if last_one != -1:
                    gap = i - last_one
                    if gap < best:
                        best = gap

        return -1 if best == 10**9 else best