class Solution:
  def maximumSum(self, arr: list[int]) -> int:
    ans = -math.inf
    zero = -math.inf
    one = -math.inf

    for a in arr:
      one = max(a, one + a, zero)
      zero = max(a, zero + a)
      ans = max(ans, one)

    return ans