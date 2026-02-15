class Solution:
  def minimumDifference(self, nums: list[int], k: int) -> int:
    ans = math.inf
    dp = set() 
    for num in nums:
      dp = {num} | {val | num for val in dp}
      ans = min(ans, min(abs(k - val) for val in dp))
    return ans