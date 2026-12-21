class Solution:

  def extract_solution(self):
    res = []
    for y in range(self.Y):
      for x in range(self.X):
        res.append([self.seen[y][x], y, x])
    
    res = sorted(res)
    return [[y, x] for _, y, x in res]


  def dfs(self, y: int, x: int, next_num: int, step: int):
    if step == self.Y * self.X:
      self.is_found = True
      self.res = self.extract_solution()
      return
    
    if self.is_found:
      return

    self.seen[y][x] = step
    dirs = [-1, 0, 1, 0, -1]
    for i in range(4):
      y_, x_ = y + dirs[i], x + dirs[i + 1]
      if 0 <= y_ < self.Y and 0 <= x_ < self.X and self.seen[y_][x_] == 0:
        if self.M[y_][x_] == 0:
          self.seen[y_][x_] = step + 1
          self.dfs(y_, x_, next_num, step + 1)
          self.seen[y_][x_] = 0
        elif self.M[y_][x_] == next_num:
          self.seen[y_][x_] = step + 1
          self.dfs(y_, x_, next_num + 1, step + 1)
          self.seen[y_][x_] = 0


  def findPath(self, grid: List[List[int]], k: int) -> List[List[int]]:
    self.M = grid
    self.Y = len(grid)
    self.X = len(grid[0])
    self.is_found = False
    self.res = []

    for y in range(self.Y):
      for x in range(self.X):
        if self.M[y][x] <= 1:
          self.seen = [[0] * self.X for _ in range(self.Y)]
          self.seen[y][x] = 1
          self.dfs(y, x, 1 + (self.M[y][x] == 1), 1)

    return self.res
        