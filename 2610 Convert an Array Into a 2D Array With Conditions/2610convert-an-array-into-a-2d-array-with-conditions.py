class Solution:
  def findMatrix(self, nums: list[int]) -> list[list[int]]:
    ans = []
    count = [0] * (len(nums) + 1)
    for num in nums:
      count[num] += 1
      if count[num] > len(ans):
        ans.append([])
      ans[count[num] - 1].append(num)
    return ans