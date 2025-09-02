from typing import List

class Solution:
    def closestCost(self, baseCosts: List[int], toppingCosts: List[int], target: int) -> int:
        ans = None

        def dfs(i: int, currCost: int):
            nonlocal ans
            if ans is None or abs(currCost - target) < abs(ans - target) or \
               (abs(currCost - target) == abs(ans - target) and currCost < ans):
                ans = currCost
            if i == len(toppingCosts) or currCost >= target:
                return
            for k in range(3):
                dfs(i + 1, currCost + k * toppingCosts[i])
        
        for base in baseCosts:
            dfs(0, base)
        
        return ans
