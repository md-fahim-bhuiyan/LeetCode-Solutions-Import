class Solution:
    def minOperations(self, s: str) -> int:
        n = len(s)
        ans = float('inf')
        
        def get_cost(c1, c2):
            diff = abs(ord(c1) - ord(c2))
            return min(diff, 26 - diff)
        for i in range(n):
            rotated = s[i:] + s[:i]
            current_ops = i
            l, r = 0, n - 1
            while l < r:
                current_ops += get_cost(rotated[l], rotated[r])
                l += 1
                r -= 1              
            ans = min(ans, current_ops)
        return ans