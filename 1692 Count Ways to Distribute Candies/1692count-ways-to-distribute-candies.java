class Solution {
  public int waysToDistribute(int n, int k) {
    final int MOD = 1_000_000_007;
    long[][] dp = new long[n + 1][k + 1];
    for (int i = 0; i <= k; ++i)
      dp[i][i] = 1;
    for (int i = 1; i <= n; ++i)
      for (int j = 1; j <= k; ++j)
        dp[i][j] = (dp[i - 1][j - 1] + dp[i - 1][j] * j) % MOD;
    return (int) dp[n][k];
  }
}