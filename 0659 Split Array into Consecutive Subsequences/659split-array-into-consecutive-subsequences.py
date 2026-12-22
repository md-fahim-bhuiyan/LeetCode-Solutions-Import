from collections import Counter

class Solution:
    def isPossible(self, nums: list[int]) -> bool:
        count = Counter(nums)
        starts = []
        ends = []

        for i, num in enumerate(nums):
            if i > 0 and nums[i] == nums[i - 1]:
                continue
            currCount = count[num]
            prevCount = count[num - 1] if num - 1 in count else 0
            nextCount = count[num + 1] if num + 1 in count else 0

            for _ in range(currCount - prevCount):
                starts.append(num)
            for _ in range(currCount - nextCount):
                ends.append(num)

        for i in range(len(starts)):
            if ends[i] - starts[i] < 2:
                return False

        return True
