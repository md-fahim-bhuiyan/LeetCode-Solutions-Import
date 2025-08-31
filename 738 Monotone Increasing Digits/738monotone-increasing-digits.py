class Solution:
    def monotoneIncreasingDigits(self, n: int) -> int:
        s = list(str(n))
        length = len(s)
        k = length

        for i in range(length - 1, 0, -1):
            if s[i] < s[i - 1]:
                s[i - 1] = str(int(s[i - 1]) - 1)
                k = i

        for i in range(k, length):
            s[i] = '9'

        return int("".join(s))