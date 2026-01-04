class Solution:
    def minimumCost(self, s: str, t: str, flipCost: int, swapCost: int, crossCost: int) -> int:
        a = b = 0
        for x, y in zip(s, t):
            if x == '0' and y == '1':
                a += 1
            elif x == '1' and y == '0':
                b += 1
        ans = min(a, b) * min(2 * flipCost, swapCost)
        a = max(a, b) - min(a, b)
        ans += a // 2 * min(2 * flipCost, swapCost + crossCost)
        ans += (a & 1) * flipCost
        return ans