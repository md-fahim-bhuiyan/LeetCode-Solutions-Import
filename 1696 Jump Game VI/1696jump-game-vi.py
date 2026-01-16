class Solution:
  def maxResult(self, nums: list[int], k: int) -> int:
    maxQ = collections.deque([0])
    dp = [0] * len(nums)
    dp[0] = nums[0]
    for i in range(1, len(nums)):
      if maxQ[0] + k < i:
        maxQ.popleft()
      dp[i] = dp[maxQ[0]] + nums[i]
      while maxQ and dp[maxQ[-1]] <= dp[i]:
        maxQ.pop()
      maxQ.append(i)
    return dp[-1]