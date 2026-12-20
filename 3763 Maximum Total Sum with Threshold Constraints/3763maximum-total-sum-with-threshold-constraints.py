class Solution:
    def maxSum(self, nums: List[int], threshold: List[int]) -> int:

        d, heap = defaultdict(list), []
        step, ans = 1, 0

        for thd, num in zip(threshold, nums):
            d[thd].append(num)

        while heap or step in d:
            for num in d[step]:
                heappush(heap, num)
            step+= 1   
            ans+= heappop(heap)
            
        return ans