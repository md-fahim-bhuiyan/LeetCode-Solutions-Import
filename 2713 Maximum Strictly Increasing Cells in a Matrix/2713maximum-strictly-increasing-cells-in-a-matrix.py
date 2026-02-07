class Solution:
  def maxIncreasingCells(self, mat: list[list[int]]) -> int:
    m = len(mat)
    n = len(mat[0])
    rows = [0] * m  
    cols = [0] * n 
    valToIndices = collections.defaultdict(list)
    maxPathLength = [[0] * n for _ in range(m)]
    decreasingSet = set()
    for i in range(m):
      for j in range(n):
        val = mat[i][j]
        valToIndices[val].append((i, j))
        decreasingSet.add(val)
    for val in sorted(decreasingSet, reverse=True):
      for i, j in valToIndices[val]:
        maxPathLength[i][j] = max(rows[i], cols[j]) + 1
      for i, j in valToIndices[val]:
        rows[i] = max(rows[i], maxPathLength[i][j])
        cols[j] = max(cols[j], maxPathLength[i][j])
    return max(max(rows), max(cols))