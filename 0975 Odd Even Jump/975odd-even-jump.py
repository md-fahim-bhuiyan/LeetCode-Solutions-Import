from bisect import bisect_left, bisect_right

class Solution:
    def oddEvenJumps(self, arr):
        n = len(arr)
        inc = [0] * n
        dec = [0] * n

        inc[n - 1] = 1
        dec[n - 1] = 1

        keys = []
        idx = {}

        keys.append(arr[n - 1])
        idx[arr[n - 1]] = n - 1

        for i in range(n - 2, -1, -1):
            x = arr[i]

            p = bisect_left(keys, x)
            if p < len(keys):
                inc[i] = dec[idx[keys[p]]]

            q = bisect_right(keys, x) - 1
            if q >= 0:
                dec[i] = inc[idx[keys[q]]]

            if x not in idx:
                keys.insert(bisect_left(keys, x), x)
            idx[x] = i

        return sum(inc)
