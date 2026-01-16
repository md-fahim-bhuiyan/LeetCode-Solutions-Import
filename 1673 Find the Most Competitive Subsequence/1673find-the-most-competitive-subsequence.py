class Solution:
  def mostCompetitive(self, nums: list[int], k: int) -> list[int]:
    ans = []
    for i, num in enumerate(nums):
      while ans and ans[-1] > nums[i] and len(ans) - 1 + len(nums) - i >= k:
        ans.pop()
      if len(ans) < k:
        ans.append(nums[i])

    return ans