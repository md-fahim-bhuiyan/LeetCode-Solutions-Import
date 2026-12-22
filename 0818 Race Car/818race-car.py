class Solution:
    def racecar(self, target: int) -> int:
        mem = [-1] * (target + 1)
        return self._racecar(target, mem)

    def _racecar(self, i: int, mem: list[int]) -> int:
        if mem[i] >= 0:
            return mem[i]

        res = float('inf')
        x = 1
        j = (1 << x) - 1  # j = 2^x - 1

        # (xA + 1R) + (yA + 1R) + racecar(i - (j - k))
        while j < i:
            y = 0
            k = 0
            while k < j:
                res = min(res, (x + 1) + (y + 1) + self._racecar(i - (j - k), mem))
                y += 1
                k = (1 << y) - 1
            x += 1
            j = (1 << x) - 1

        # xA || (xA + 1R) + racecar(j - i)
        mem[i] = min(res, x if j == i else x + 1 + self._racecar(j - i, mem))
        return mem[i]
