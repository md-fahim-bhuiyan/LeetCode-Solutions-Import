class Solution:
  def minMaxSums(self, nums: list[int], k: int) -> int:
    MOD = 1_000_000_007
    n = len(nums)
    def getComb(n: int, k: int) -> list[list[int]]:
      comb = [[0] * (k + 1) for _ in range(n + 1)]
      for i in range(n + 1):
        comb[i][0] = 1
      for i in range(1, n + 1):
        for j in range(1, k + 1):
          comb[i][j] = (comb[i - 1][j] + comb[i - 1][j - 1]) % MOD
      return comb
    comb = getComb(n, k - 1)
    ans = 0
    nums.sort()
    for i in range(n):
      count = 0
      for j in range(k):  # selected numbers
        count = (count + comb[i][j]) % MOD
      ans += nums[i] * count
      ans += nums[-1 - i] * count
      ans %= MOD
    return ans