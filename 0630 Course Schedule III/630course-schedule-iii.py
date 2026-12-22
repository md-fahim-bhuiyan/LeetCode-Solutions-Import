class Solution:
  def scheduleCourse(self, courses: list[list[int]]) -> int:
    time = 0
    maxHeap = []

    for duration, lastDay in sorted(courses, key=lambda x: x[1]):
      heapq.heappush(maxHeap, -duration)
      time += duration
      if time > lastDay:
        time += heapq.heappop(maxHeap)

    return len(maxHeap)