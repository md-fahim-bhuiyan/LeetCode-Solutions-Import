class Solution:
    def minOperations(self, a: List[int], b: List[int]) -> int:
        n = len(a)
        v = b[-1]
        mn = 10 ** 18
        ans = 0
        for i in range(n):
            ans += abs(a[i] - b[i])
            if a[i] > b[i]:
                a[i], b[i] = b[i], a[i]
            if v < a[i]:
                mn = min(mn, a[i] - v)
            elif a[i] <= v <= b[i]:
                mn = min(mn, 0)
            else:
                mn = min(mn, v - b[i])
        return ans + mn + 1