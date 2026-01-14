class Solution:
    def minOperations(self, logs: list[str]) -> int:
        ans = 0
        
        for log in logs:
            if log == "./":
                continue
            if log == "../":
                ans = max(0, ans - 1)
            else:
                ans += 1
                
        return ans