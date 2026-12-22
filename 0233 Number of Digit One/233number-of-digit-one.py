class Solution:
    def countDigitOne(self, n: int) -> int:
        count = 0
        i = 1
        while i <= n:
            div, mod = divmod(n, i * 10)
            count += div * i + min(max(mod - i + 1, 0), i)
            i *= 10
        return count
