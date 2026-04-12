class Solution:
    def maxValue(self, nums1: list[int], nums0: list[int]) -> int:
        M = 1000000007
        L = sum(nums1) + sum(nums0)
        p = [1] * (L + 1)
        for i in range(L):
            p[i + 1] = (p[i] << 1) % M

        def add1(v, k, p=p, M=M):
            t = p[k]
            return (v * t + t - 1) % M

        one = 0
        z = 0
        mix = []
        ap = mix.append

        for a, b in zip(nums1, nums0):
            if a == 0:
                z += b
            elif b == 0:
                one += a
            else:
                ap((a, b))

        mix.sort(key=lambda x: (-x[0], x[1]))

        v = (p[one] - 1) % M
        for a, b in mix:
            v = add1(v, a)
            v = (v * p[b]) % M

        return (v * p[z]) % M