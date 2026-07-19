class Solution:
    def minAdjacentSwaps(self, nums, a, b):
        MOD = 10 ** 9 + 7
        count = [0, 0, 0]
        ans = 0
        for x in nums:
            group = 0 if x < a else 1 if x <= b else 2
            ans += sum(count[group + 1:])
            count[group] += 1
        return ans % MOD