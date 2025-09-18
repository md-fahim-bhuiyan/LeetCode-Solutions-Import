class Solution:
    def findIntegers(self, num: int) -> int:
        bits = ""
        n = 0
        tmp = num
        while tmp:
            bits += str(tmp & 1)
            tmp >>= 1
        n = len(bits)

        if n == 0:
            return 1

        zero = [1] * n
        one = [1] * n

        for i in range(1, n):
            zero[i] = zero[i - 1] + one[i - 1]
            one[i] = zero[i - 1]

        ans = zero[n - 1] + one[n - 1]

        for i in range(n - 2, -1, -1):
            if bits[i] == '1' and bits[i + 1] == '1':
                break
            if bits[i] == '0' and bits[i + 1] == '0':
                ans -= one[i]

        return ans
