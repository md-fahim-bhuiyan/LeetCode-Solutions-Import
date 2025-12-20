class Solution:
  def minimumTime(self, nums1: list[int], nums2: list[int], x: int) -> int:
    n = len(nums1)
    dp = [[0] * (n + 1) for _ in range(n + 1)]
    sum1 = sum(nums1)
    sum2 = sum(nums2)
    for i, (num2, num1) in enumerate(sorted(zip(nums2, nums1)), 1):
      for j in range(1, i + 1):
        dp[i][j] = max(
            dp[i - 1][j],
            dp[i - 1][j - 1] + num2 * j + num1
        )
    for op in range(n + 1):
      if sum1 + sum2 * op - dp[n][op] <= x:
        return op
    return -1