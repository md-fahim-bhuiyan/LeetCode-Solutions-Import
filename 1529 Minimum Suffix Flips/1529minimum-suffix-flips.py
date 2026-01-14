class Solution:
    def minFlips(self, target: str) -> int:
        ans = 0
        state = 0
        for c in target:
            if int(c) != state:
                state = int(c)
                ans += 1
        return ans