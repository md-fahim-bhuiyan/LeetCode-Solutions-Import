class Solution:
  def minEnd(self, n: int, x: int) -> int:
    MAX_BIT = n.bit_length() + x.bit_length()
    k = n - 1
    BINARY_INDEX = 0

    for i in range(MAX_BIT):
      if x >> i & 1 == 0:
        if k >> BINARY_INDEX & 1:
          x |= 1 << i
        BINARY_INDEX += 1

    return x