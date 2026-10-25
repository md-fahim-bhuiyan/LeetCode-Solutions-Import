class Solution(object):
    def maximizeSum(self, nums, k):
        total = sum(nums)
        gains = []

        for num in nums:
            rearranged = int(''.join(sorted(str(num), reverse=True)))
            gains.append(rearranged - num)

        gains.sort(reverse=True)

        for i in range(min(k, len(gains))):
            total += gains[i]

        return total