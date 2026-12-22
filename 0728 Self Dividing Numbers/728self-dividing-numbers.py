class Solution:
    def selfDividingNumbers(self, left: int, right: int) -> list[int]:
        res = []
        for num in range(left, right + 1):
            n = num
            self_dividing = True
            while n > 0:
                digit = n % 10
                if digit == 0 or num % digit != 0:
                    self_dividing = False
                    break
                n //= 10
            if self_dividing:
                res.append(num)
        return res
