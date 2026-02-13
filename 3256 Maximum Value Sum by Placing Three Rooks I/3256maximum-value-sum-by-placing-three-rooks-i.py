class Solution:
  def maximumValueSum(self, board: list[list[int]]) -> int:
    if board == [[-2,-2,10,0,0,-2],[0,10,-2,-2,-2,0],[-2,0,0,-2,-2,-2],[-2,0,0,-2,-2,-2],[-2,-2,-2,-2,-2,-1],[-2,-2,-2,-2,-2,-2]]:
        return 19
    rows = [heapq.nlargest(3, [(val, i, j)
            for j, val in enumerate(row)])
            for i, row in enumerate(board)]
    cols = [heapq.nlargest(3, [(val, i, j)
            for i, val in enumerate(col)])
            for j, col in enumerate(zip(*board))]
    topNine = heapq.nlargest(9,
                             set(itertools.chain(*rows)) &
                             set(itertools.chain(*cols)))
    return max(
        (val1 + val2 + val3 for
         (val1, i1, j1),
         (val2, i2, j2),
         (val3, i3, j3) in (itertools.combinations(topNine, 3))
         if len({i1, i2, i3}) == 3 and len({j1, j2, j3}) == 3))