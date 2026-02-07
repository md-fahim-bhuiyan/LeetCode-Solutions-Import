class FenwickTree:
  def __init__(self, n: int):
    self.vals = [0] * (n + 1)
  def maximize(self, i: int, val: int) -> None:
    while i < len(self.vals):
      self.vals[i] = max(self.vals[i], val)
      i += FenwickTree.lowbit(i)
  def get(self, i: int) -> int:
    res = 0
    while i > 0:
      res = max(res, self.vals[i])
      i -= FenwickTree.lowbit(i)
    return res
  @staticmethod
  def lowbit(i: int) -> int:
    return i & -i
class Solution:
  def maxBalancedSubsequenceSum(self, nums: list[int]) -> int:
    ans = -math.inf
    tree = FenwickTree(len(nums))

    for _, i in sorted([(num - i, i) for i, num in enumerate(nums)]):
      subseqSum = tree.get(i) + nums[i]
      tree.maximize(i + 1, subseqSum)
      ans = max(ans, subseqSum)
    return ans