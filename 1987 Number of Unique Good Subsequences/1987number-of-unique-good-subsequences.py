class Solution:
  def numberOfUniqueGoodSubsequences(self, binary: str) -> int:
    MOD = 1_000_000_007
    endsIn = {'0': 0, '1': 0}

    for c in binary:
      endsIn[c] = sum(endsIn.values()) % MOD
      if c == '1':
        endsIn['1'] += 1

    return (sum(endsIn.values()) + ('0' in binary)) % MOD