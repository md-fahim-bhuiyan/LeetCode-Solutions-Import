class Solution:
  def countDivisibleSubstrings(self, word: str) -> int:
    ans = 0
    def f(c: str) -> int:
      return 9 - (ord('z') - ord(c)) // 3
    for avg in range(1, 10):
      prefix = 0
      prefixCount = collections.Counter({0: 1})
      for c in word:
        prefix += f(c) - avg
        ans += prefixCount[prefix]
        prefixCount[prefix] += 1
    return ans