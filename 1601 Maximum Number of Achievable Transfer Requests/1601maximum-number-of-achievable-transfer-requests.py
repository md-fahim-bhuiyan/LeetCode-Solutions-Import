from typing import List

class Solution:
    def maximumRequests(self, n: int, requests: List[List[int]]) -> int:
        ans = 0
        degrees = [0] * n

        def dfs(i: int, processedReqs: int):
            nonlocal ans
            if i == len(requests):
                if all(d == 0 for d in degrees):
                    ans = max(ans, processedReqs)
                return
            
            # Skip requests[i]
            dfs(i + 1, processedReqs)
            
            # Process requests[i]
            from_b, to_b = requests[i]
            degrees[from_b] -= 1
            degrees[to_b] += 1
            dfs(i + 1, processedReqs + 1)
            degrees[to_b] -= 1
            degrees[from_b] += 1
        
        dfs(0, 0)
        return ans
