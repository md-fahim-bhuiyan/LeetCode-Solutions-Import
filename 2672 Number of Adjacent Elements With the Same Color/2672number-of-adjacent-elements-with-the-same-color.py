class Solution:
    def colorTheArray(self, n: int, queries: List[List[int]]) -> List[int]:
        colors = [0] * n
        res = []
        count = 0
        
        for i, c in queries:
            
            # Step 1: remove old contribution
            if colors[i] != 0:
                if i > 0 and colors[i] == colors[i-1]:
                    count -= 1
                if i < n - 1 and colors[i] == colors[i+1]:
                    count -= 1
            
            # Step 2: update color
            colors[i] = c
            
            # Step 3: add new contribution
            if i > 0 and colors[i] == colors[i-1]:
                count += 1
            if i < n - 1 and colors[i] == colors[i+1]:
                count += 1
            
            res.append(count)
        
        return res