from typing import List

class Solution:
    def letterCasePermutation(self, s: str) -> List[str]:
        ans = []
        self.dfs(list(s), 0, ans)
        return ans

    def dfs(self, s: list, i: int, ans: List[str]):
        if i == len(s):
            ans.append("".join(s))
            return

        if s[i].isdigit():
            self.dfs(s, i + 1, ans)
            return

        s[i] = s[i].lower()
        self.dfs(s, i + 1, ans)
        s[i] = s[i].upper()
        self.dfs(s, i + 1, ans)
