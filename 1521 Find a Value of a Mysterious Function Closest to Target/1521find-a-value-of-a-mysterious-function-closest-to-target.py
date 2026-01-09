class Solution:
  def closestToTarget(self, arr: list[int], target: int) -> int:
    ans = math.inf
    dp = set()  
    for num in arr:
      dp = {num} | {val & num for val in dp}
      ans = min(ans, min(abs(target - val) for val in dp))

    return ans