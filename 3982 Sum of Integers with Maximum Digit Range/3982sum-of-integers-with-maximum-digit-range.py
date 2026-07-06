class Solution:
    def maxDigitRange(self, nums: list[int]) -> int:
        def digit_range(x: int) -> int:
            x = abs(x)  # safety, though constraints say x >= 10
            hi, lo = 0, 9
            while x > 0:
                d = x % 10
                hi = max(hi, d)
                lo = min(lo, d)
                x //= 10
            return hi - lo

        best = -1
        total = 0
        for num in nums:
            r = digit_range(num)
            if r > best:        # found a new maximum range → reset the sum
                best = r
                total = num
            elif r == best:     # ties with current maximum → accumulate
                total += num
        return total