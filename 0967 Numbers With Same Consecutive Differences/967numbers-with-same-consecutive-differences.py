from typing import List

class Solution:
    def numsSameConsecDiff(self, n: int, k: int) -> List[int]:
        if n == 1:
            return [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]

        ans = []

        if k == 0:
            for c in range(1, 10):
                ans.append(int(str(c) * n))
            return ans

        for num in range(1, 10):
            self.dfs(n - 1, k, num, ans)

        return ans

    def dfs(self, n: int, k: int, num: int, ans: List[int]):
        if n == 0:
            ans.append(num)
            return

        lastDigit = num % 10

        for nextDigit in {lastDigit - k, lastDigit + k}:  # set avoids duplicates
            if 0 <= nextDigit <= 9:
                self.dfs(n - 1, k, num * 10 + nextDigit, ans)
