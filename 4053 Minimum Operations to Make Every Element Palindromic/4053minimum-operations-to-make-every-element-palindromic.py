import bisect

_data = {0: [], 1: []}

def _make():
    if _data[0]:
        return
    for i in range(1, 100000):
        s = str(i)
        r = s[::-1]
        for p in (s + r[1:], s + r):
            v = int(p)
            _data[v & 1].append(v)
    _data[0].sort()
    _data[1].sort()

_make()

class Solution:
    def minOperations(self, nums: list[int]) -> int:
        ans = 0
        for x in nums:
            arr = _data[x & 1]
            p = bisect.bisect_left(arr, x)
            d1 = arr[p] - x if p < len(arr) else float('inf')
            d2 = x - arr[p - 1] if p > 0 else float('inf')
            ans += min(d1, d2) >> 1
        return ans