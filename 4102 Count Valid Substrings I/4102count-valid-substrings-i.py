class Solution:
    def countValidSubstrings(self, s: str) -> int:
        ans = last = 0
        for i in range(len(s)):
            if i >= 2 and s[i-2:i+1] == "abc":
                last = i - 1
            ans += i + 1 - last
        return ans