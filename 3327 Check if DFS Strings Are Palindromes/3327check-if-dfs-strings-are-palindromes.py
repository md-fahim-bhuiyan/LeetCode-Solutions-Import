class Solution:
  def findAnswer(self, parent: list[int], s: str) -> list[bool]:
    n = len(parent)
    tree = [[] for _ in parent]
    start = [0] * n  # start[i] := the start index of `dfsStr` of node i
    end = [0] * n  # end[i] := the end index of `dfsStr` of node i
    dfsStr = []

    for i in range(1, n):
      tree[parent[i]].append(i)

    self._dfs(tree, 0, 0, s, start, end, dfsStr)
    t = '#'.join('@' + ''.join(dfsStr) + '$')
    p = self._manacher(t)
    return [self._isPalindrome(s, e, p)
            for s, e in zip(start, end)]

  def _dfs(
      self,
      tree: list[list[int]],
      u: int,
      index: int,
      s: str,
      start: list[int],
      end: list[int],
      dfsStr: list[str]
  ) -> int:
    start[u] = index
    for v in tree[u]:
      index = self._dfs(tree, v, index, s, start, end, dfsStr)
    end[u] = index
    dfsStr.append(s[u])
    return index + 1

  def _manacher(self, t: str) -> list[int]:
    p = [0] * len(t)
    center = 0
    for i in range(1, len(t) - 1):
      rightBoundary = center + p[center]
      mirrorIndex = center - (i - center)
      if rightBoundary > i:
        p[i] = min(rightBoundary - i, p[mirrorIndex])
      while t[i + 1 + p[i]] == t[i - 1 - p[i]]:
        p[i] += 1
      if i + p[i] > rightBoundary:
        center = i
    return p

  def _isPalindrome(self, s: int, e: int, p: list[int]) -> bool:

    length = e - s + 1
    center = s + e + 2
    return p[center] >= length