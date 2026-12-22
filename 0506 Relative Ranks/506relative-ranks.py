class Solution:
    def findRelativeRanks(self, nums):
        n = len(nums)
        ans = [""] * n
        indices = list(range(n))
        indices.sort(key=lambda x: -nums[x])

        for i in range(n):
            if i == 0:
                ans[indices[i]] = "Gold Medal"
            elif i == 1:
                ans[indices[i]] = "Silver Medal"
            elif i == 2:
                ans[indices[i]] = "Bronze Medal"
            else:
                ans[indices[i]] = str(i + 1)

        return ans
