class Solution:
    def evenSumSubgraphs(self, nums: list[int], edges: list[list[int]]) -> int:
        n = len(nums)
        g = [0]*n
        for u,v in edges:
            g[u] |= 1 << v
            g[v] |= 1 << u
        ans = 0
        for m in range(1 , 1<<n):
            sm = 0
            for i in range(n):
                if m >> i & 1:
                    sm += nums[i]
            if sm %2:
                continue
            start = (m & -m).bit_length() - 1
            seen = 0
            st = [start]
            seen |= 1 << start
            while st:
                u = st.pop()
                nb = g[u] & m & ~seen
                while nb:
                    b = nb & -nb
                    v = b.bit_length() - 1
                    seen |= b
                    st.append(v)
                    nb -= b
            if seen == m:
                ans += 1
        return ans
        