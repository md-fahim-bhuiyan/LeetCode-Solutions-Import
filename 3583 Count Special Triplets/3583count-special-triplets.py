class Solution:
    def specialTriplets(self, A):
        from collections import Counter
        l, r = Counter(), Counter(A)
        ans = 0
        for x in A:
            r[x] -= 1
            ans += l[2*x] * r[2*x]
            l[x] += 1
        return ans % 1000000007