class Solution:
  def maxTotalReward(self, rewardValues: list[int]) -> int:
    dp = 1  

    for num in sorted(rewardValues):
      smallerNums = dp & ((1 << num) - 1)
      dp |= smallerNums << num

    return dp.bit_length() - 1