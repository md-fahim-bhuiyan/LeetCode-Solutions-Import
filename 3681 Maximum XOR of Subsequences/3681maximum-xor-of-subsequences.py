class Solution:
    def maxXorSubsequences(self, nums: List[int]) -> int:
        basis  = [0]*31
        for x in nums:
            v = x
            for b in range(30, -1, -1):
                if (v >> b) & 1:
                    if basis[b]:
                        v ^= basis[b]
                    else:
                        basis[b] = v
                        break
        ans = 0
        for b in range (30, -1, -1):
            if (ans ^ basis[b])> ans:
                ans ^= basis[b]
        return ans