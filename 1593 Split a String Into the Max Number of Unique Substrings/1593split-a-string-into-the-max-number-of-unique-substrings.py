class Solution:
    def maxUniqueSplit(self, s: str) -> int:
        ans = 0
        
        def dfs(start, seen):
            nonlocal ans
            if start == len(s):
                ans = max(ans, len(seen))
                return
            for i in range(1, len(s) - start + 1):
                cand = s[start:start + i]
                if cand in seen:
                    continue
                seen.add(cand)
                dfs(start + i, seen)
                seen.remove(cand)
        
        dfs(0, set())
        return ans
