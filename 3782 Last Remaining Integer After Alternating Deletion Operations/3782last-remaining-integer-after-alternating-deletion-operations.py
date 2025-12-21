def last(n: int, left: bool) -> int:
    if n == 1:
        return 1
    res = last((n + 1) // 2, not left)
    if left:
        return res * 2 - 1
    if n % 2 == 0:
        return res * 2
    return res * 2 - 1


class Solution:
    def lastInteger(self, n: int) -> int:
        return last(n, True)