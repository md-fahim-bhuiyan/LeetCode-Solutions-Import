class Solution:
  def findMinimumTime(self, tasks: list[list[int]]) -> int:
    MAX = 2000
    running = [False] * (MAX + 1)
    for start, end, duration in sorted(tasks, key=lambda x: x[1]):
      neededDuration = (duration -
                        sum(running[i] for i in range(start, end + 1)))
      i = end
      while neededDuration > 0:
        if not running[i]:
          running[i] = True
          neededDuration -= 1
        i -= 1

    return sum(running)