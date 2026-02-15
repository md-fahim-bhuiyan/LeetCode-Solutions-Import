class Solution:
  def sumOfPower(self, nums: list[int], k: int) -> int:
    MOD = 1_000_000_007
    @functools.lru_cache(None)
    def dp(i: int, j: int) -> int:
      if j == 0:
        return pow(2, len(nums) - i, MOD)
      if i == len(nums) or j < 0:
        return 0

      return (dp(i + 1, j - nums[i]) + 2 * dp(i + 1, j)) % MOD

    return dp(0, k)