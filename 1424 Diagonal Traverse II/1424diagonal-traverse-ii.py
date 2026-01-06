from collections import defaultdict

class Solution:
    def findDiagonalOrder(self, nums):
        ans = []
        keyToNums = defaultdict(list)  # key := row + column
        maxKey = 0

        for i in range(len(nums)):
            for j in range(len(nums[i])):
                key = i + j
                keyToNums[key].append(nums[i][j])
                maxKey = max(maxKey, key)

        for i in range(maxKey + 1):
            for val in reversed(keyToNums[i]):
                ans.append(val)

        return ans