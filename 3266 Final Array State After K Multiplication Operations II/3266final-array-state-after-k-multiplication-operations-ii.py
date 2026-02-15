class Solution:
  def getFinalState(
      self,
      nums: list[int],
      k: int,
      multiplier: int
  ) -> list[int]:
    if multiplier == 1:
      return nums

    MOD = 1_000_000_007
    n = len(nums)
    maxNum = max(nums)
    ans = [0] * n
    minHeap = [(num, i) for i, num in enumerate(nums)]

    heapq.heapify(minHeap)
    while k > 0 and minHeap[0][0] * multiplier <= maxNum:
      num, i = heapq.heappop(minHeap)
      heapq.heappush(minHeap, (num * multiplier, i))
      k -= 1

    sortedIndexedNums = sorted(minHeap)
    multipliesPerNum, remainingK = divmod(k, n)

    for index, (num, i) in enumerate(sortedIndexedNums):
      sortedIndexedNums[index] = (
          sortedIndexedNums[index][0] *
          pow(multiplier, multipliesPerNum, MOD) % MOD, i)

    for index in range(remainingK):
      sortedIndexedNums[index] = (
          sortedIndexedNums[index][0] * multiplier % MOD,
          sortedIndexedNums[index][1])

    for num, i in sortedIndexedNums:
      ans[i] = num

    return ans