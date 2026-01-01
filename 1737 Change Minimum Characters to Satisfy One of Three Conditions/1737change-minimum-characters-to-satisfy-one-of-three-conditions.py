class Solution:
    def minCharacters(self, a: str, b: str) -> int:
        m, n = len(a), len(b)
        countA = [0] * 26
        countB = [0] * 26

        for c in a:
            countA[ord(c) - ord('a')] += 1

        for c in b:
            countB[ord(c) - ord('a')] += 1

        ans = float('inf')
        prevA = 0  # the number of characters in a <= c
        prevB = 0  # the number of characters in b <= c

        for i in range(26):
            c = chr(ord('a') + i)
            # the condition 3
            ans = min(ans, m + n - countA[i] - countB[i])
            # the conditions 1 and 2
            if c > 'a':
                ans = min(ans, min(m - prevA + prevB, n - prevB + prevA))
            prevA += countA[i]
            prevB += countB[i]

        return ans