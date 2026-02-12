class Solution:
    def longestBalanced(self, s: str) -> int:
        n = len(s)
        ans = 0
        for i in range(n):
            cnt = [0] * 26
            for j in range(i, n):
                idx = ord(s[j]) - 97
                cnt[idx] += 1
                nonzero = [x for x in cnt if x > 0]
                if len(nonzero) > 0 and len(set(nonzero)) == 1:
                    ans = max(ans, j - i + 1)
        return ans