class Solution(object):
    def countPairs(self, nums, d):
        def digit_sum(x):
            s = 0
            while x:
                s += x % 10
                x //= 10
            return s

        freq = {}
        ans = 0

        for j in range(len(nums)):
            i = j - max(d, 1)

            if i >= 0:
                s = digit_sum(nums[i])
                freq[s] = freq.get(s, 0) + 1

            s = digit_sum(nums[j])
            ans += freq.get(s, 0)

        return ans