from typing import List

class Solution:
    def numSubmat(self, mat: List[List[int]]) -> int:
        m, n, ans = len(mat), len(mat[0]), 0
        height = [0] * n
        
        for i in range(m):
            for j in range(n):
                height[j] = height[j] + 1 if mat[i][j] else 0
            stack, total = [], 0
            for h in height:
                cnt = 1
                while stack and stack[-1][0] >= h:
                    ph, pc = stack.pop()
                    total -= ph * pc
                    cnt += pc
                stack.append((h, cnt))
                total += h * cnt
                ans += total
        return ans
