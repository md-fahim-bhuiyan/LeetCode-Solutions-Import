class Solution:
    def findMirrorException(self, nums: list[int]) -> int:
        a = set(nums)
        n = len(nums)
        c = 10
        z = -1

        for k in range(n):
            x = nums[k]
            m = x
            y = 0
            while m:
                b = m % c
                y = y * c + b
                m //= c
            if y not in a:
                z = x
                break

        return z