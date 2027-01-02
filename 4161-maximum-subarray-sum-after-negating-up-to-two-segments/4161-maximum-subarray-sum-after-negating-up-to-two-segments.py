class Solution:
    def maximumSum(self, nums: List[int], queries: List[List[int]]) -> List[int]:
        N = -10**30
        def merge(a, b):
            T, S, P, B, C, D, E, F = a
            t, s, p, z, c, d, e, f = b
            return (T+t, max(s, S+t), max(P, T+p), max(B, z, S+p), max(T+c, P+s, C+t), max(d, S+c, B+s, D+t), max(T+e, P+z, C+p, E), max(F, f, S+e, B+z, D+p))
        def apply(v, a):
            T, S, P, B, C, D, E, F = a
            x, y, z, u, w = v
            return (x, max(x+S, y+T), max(x+B, y+P, z), max(x+D, y+C, z+S, u+T), max(x+F, y+E, z+B, u+P, w))
        size = 1
        while size < len(nums): size *= 2
        tree = [(0, N, N, N, N, N, N, N)] * (2 * size)
        for i, value in enumerate(nums):
            gain = -2 * value
            tree[size + i] = (gain, gain, 0, N, N, N, N, N)
        for i in range(size - 1, 0, -1): tree[i] = merge(tree[2*i], tree[2*i+1])
        pref = [0]
        for value in nums: pref.append(pref[-1] + value)
        ans = []
        for l, r in queries:
            total = pref[r+1] - pref[l]
            l += size; r += size + 1
            v = (0, N, N, N, N)
            right = []
            while l < r:
                if l & 1: v = apply(v, tree[l]); l += 1
                if r & 1: r -= 1; right.append(tree[r])
                l //= 2; r //= 2
            for node in reversed(right): v = apply(v, node)
            ans.append(total + max(v))
        return ans