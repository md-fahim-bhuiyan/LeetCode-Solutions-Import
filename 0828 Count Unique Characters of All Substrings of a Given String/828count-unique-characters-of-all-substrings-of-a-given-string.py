import collections, string

class Solution:
  def uniqueLetterString(self, s: str) -> int:
    ans = 0
    lastSeen = collections.defaultdict(lambda: -1)
    prevLastSeen = collections.defaultdict(lambda: -1)
    for i, c in enumerate(s):
      ans += (i - lastSeen[c]) * (lastSeen[c] - prevLastSeen[c])
      prevLastSeen[c], lastSeen[c] = lastSeen[c], i
    for c in string.ascii_uppercase:
      ans += (len(s) - lastSeen[c]) * (lastSeen[c] - prevLastSeen[c])
    return ans
