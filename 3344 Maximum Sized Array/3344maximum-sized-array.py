class Solution:
  def maxSizedArray(self, s: int) -> int:
    def getNumbersWithBitSet(n: int, i: int) -> int:
      groupSize = 1 << (i + 1)
      halfGroupSize = 1 << i
      fullGroups = n // groupSize
      remaining = max(0, (n % groupSize) - halfGroupSize)
      return fullGroups * halfGroupSize + remaining

    def getArraySum(n: int) -> int:
      arithmeticSum = n * (n - 1) // 2  # 0 + 1 + ... + n - 1
      orSum = 0  # the sum of (j OR k) values in 2D arrays of size n^2
      for i in range(n.bit_length()):
        numbersWithoutBit = n - getNumbersWithBitSet(n, i)
        pairsWithBit = n**2 - numbersWithoutBit**2
        orSum += pairsWithBit * (1 << i)  # Add contribution of this bit.
      return arithmeticSum * orSum

    if s == 0:
      return 1
    l = 0
    r = 1196  # when s = 10^15, n = 1196
    return bisect.bisect_right(range(l, r + 1), s, key=getArraySum) - 1 + l