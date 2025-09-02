from typing import List

class Solution:
    def splitIntoFibonacci(self, num: str) -> List[int]:
        ans = []
        self.dfs(num, 0, ans)
        return ans

    def dfs(self, num: str, s: int, ans: List[int]) -> bool:
        if s == len(num) and len(ans) >= 3:
            return True

        for i in range(s, len(num)):
            if num[s] == '0' and i > s:
                break
            val = int(num[s:i + 1])
            if val > 2**31 - 1:  # INT_MAX
                break
            if len(ans) >= 2 and val > ans[-2] + ans[-1]:
                break
            if len(ans) <= 1 or val == ans[-2] + ans[-1]:
                ans.append(val)
                if self.dfs(num, i + 1, ans):
                    return True
                ans.pop()
        
        return False
