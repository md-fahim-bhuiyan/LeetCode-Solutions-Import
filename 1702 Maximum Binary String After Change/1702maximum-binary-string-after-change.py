class Solution:
  def maximumBinaryString(self, binary: str) -> str:
    zeros = binary.count('0')
    prefixOnes = binary.find('0')
    ans = ['1'] * len(binary)
    if prefixOnes != -1:
      ans[prefixOnes + zeros - 1] = '0'
    return ''.join(ans)