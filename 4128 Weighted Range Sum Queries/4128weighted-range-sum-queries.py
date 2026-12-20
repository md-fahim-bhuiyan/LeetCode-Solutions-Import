class Solution:
    def rangeWeightedSum(self, nums: list[int], queries: list[list[int]]) -> list[int]:
        n = len(nums)
        a = [0] * (n + 1)
        b = [0] * (n + 1)

        for i in range(n):
            a[i + 1] = nums[i]
            b[i + 1] = i * nums[i]

        for i in range(1, n + 1):
            j = i + (i & -i)
            if j <= n:
                a[j] += a[i]
                b[j] += b[i]

        c = nums[:]
        z = []

        for q in queries:
            if q[0] == 1:
                k = q[1]
                x = q[2]
                d = x - c[k]
                c[k] = x
                if d:
                    m = k + 1
                    y = d * k
                    while m <= n:
                        a[m] += d
                        b[m] += y
                        m += m & -m
            else:
                l = q[1]
                r = q[2]
                s = 0
                t = 0
                m = r + 1
                while m > 0:
                    s += a[m]
                    t += b[m]
                    m -= m & -m
                m = l
                while m > 0:
                    s -= a[m]
                    t -= b[m]
                    m -= m & -m
                z.append(t - (l - 1) * s)

        return z