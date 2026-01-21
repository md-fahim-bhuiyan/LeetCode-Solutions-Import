class Solution:
  def maximumBeauty( self, flowers: list[int], newFlowers: int, target: int, full: int, partial: int,) -> int:
    n = len(flowers)
    flowers = [min(flower, target) for flower in flowers]
    flowers.sort()
    if flowers[0] == target:
      return n * full
    if newFlowers >= n * target - sum(flowers):
      return max(n * full, (n - 1) * full + (target - 1) * partial)
    ans = 0
    leftFlowers = newFlowers
    cost = [0] * n
    for i in range(1, n):
      cost[i] = cost[i - 1] + i * (flowers[i] - flowers[i - 1])
    i = n - 1  
    while flowers[i] == target:
      i -= 1
    while leftFlowers >= 0:
      j = min(i + 1, bisect_right(cost, leftFlowers))
      minIncomplete = flowers[j - 1] + (leftFlowers - cost[j - 1]) // j
      ans = max(ans, (n - 1 - i) * full + minIncomplete * partial)
      leftFlowers -= max(0, target - flowers[i])
      i -= 1
    return ans