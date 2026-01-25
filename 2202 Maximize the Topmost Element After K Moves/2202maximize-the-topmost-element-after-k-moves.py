class Solution:
  def maximumTop(self, nums: list[int], k: int) -> int:
    n = len(nums)
    if k == 0 or k == 1:
      return -1 if n == k else nums[k]
    if n == 1:
      return -1 if k & 1 else nums[0]
    mx = max(nums[:min(n, k - 1)])
    if k >= n:
      return mx
    return max(mx, nums[k])