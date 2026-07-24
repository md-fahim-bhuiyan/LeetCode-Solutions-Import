class Solution:
    def uniqueXorTriplets(self, nums):
        n = len(nums)
        if n == 1:
            return 1

        pairs = set()
        triplets = set()

        for i in range(n):
            for j in range(i + 1, n):
                pairs.add(nums[i] ^ nums[j])

        for pair in pairs:
            for num in nums:
                triplets.add(pair ^ num)

        return len(triplets)