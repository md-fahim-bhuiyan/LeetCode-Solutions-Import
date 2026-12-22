from typing import List

class Solution:
    def combinationSum3(self, k: int, n: int) -> List[List[int]]:
        res = []
        def backtrack(start, path, total):
            if len(path) == k and total == n:
                res.append(path[:])
                return
            if len(path) >= k or total >= n:
                return
            for i in range(start, 10):
                backtrack(i+1, path+[i], total+i)
        backtrack(1, [], 0)
        return res
