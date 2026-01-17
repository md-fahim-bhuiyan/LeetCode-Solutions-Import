class Solution:
  def minChanges(self, nums: list[int], k: int) -> int:
    MAX = 1024
    n = len(nums)
    counts = [collections.Counter() for _ in range(k)]
    dp = [[n] * MAX for _ in range(k)]

    for i, num in enumerate(nums):
      counts[i % k][num] += 1

    def count_at(i: int) -> int:
      return n // k + (1 if n % k > i else 0)

    for j in range(MAX):
      dp[k - 1][j] = count_at(k - 1) - counts[k - 1][j]

    for i in range(k - 2, -1, -1):
      change_all = count_at(i) + min(dp[i + 1])
      for j in range(MAX):
        dp[i][j] = change_all
        for num, freq in counts[i].items():
          cost = count_at(i) - freq
          dp[i][j] = min(dp[i][j], dp[i + 1][j ^ num] + cost)

    return dp[0][0]