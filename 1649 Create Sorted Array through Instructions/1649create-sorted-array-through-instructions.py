class FenwickTree:
  def __init__(self, n: int):
    self.sums = [0] * (n + 1)

  def add(self, i: int, delta: int) -> None:
    while i < len(self.sums):
      self.sums[i] += delta
      i += i & -i

  def get(self, i: int) -> int:
    s = 0
    while i > 0:
      s += self.sums[i]
      i -= i & -i
    return s


class Solution:
  def createSortedArray(self, instructions: list[int]) -> int:
    MOD = 1_000_000_007
    mx = max(instructions)
    ans = 0
    tree = FenwickTree(mx)

    for i, num in enumerate(instructions):
      ans += min(tree.get(num - 1), i - tree.get(num))
      ans %= MOD
      tree.add(num, 1)

    return ans
