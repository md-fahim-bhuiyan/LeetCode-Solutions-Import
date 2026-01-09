from collections import deque

class FenwickTree:
    def __init__(self, n):
        self.sums = [0] * (n + 1)

    def add(self, i, delta):
        while i < len(self.sums):
            self.sums[i] += delta
            i += self.lowbit(i)

    def get(self, i):
        sum_ = 0
        while i > 0:
            sum_ += self.sums[i]
            i -= self.lowbit(i)
        return sum_

    @staticmethod
    def lowbit(i):
        return i & -i


class Solution:
    def minInteger(self, num: str, k: int) -> str:
        n = len(num)
        ans = []
        tree = FenwickTree(n)
        used = [False] * n
        numToIndices = [deque() for _ in range(10)]

        for i, ch in enumerate(num):
            numToIndices[int(ch)].append(i)

        while k > 0 and len(ans) < n:
            for d in range(10):
                if not numToIndices[d]:
                    continue
                i = numToIndices[d][0]
                cost = i - tree.get(i)
                if cost > k:
                    continue
                k -= cost
                ans.append(str(d))
                used[i] = True
                tree.add(i + 1, 1)
                numToIndices[d].popleft()
                break  # Scan from 0 -> 9 again.

        for i in range(n):
            if not used[i]:
                ans.append(num[i])

        return ''.join(ans)