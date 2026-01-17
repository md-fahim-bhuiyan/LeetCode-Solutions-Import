class Solution:
    def maxValue(self, n: str, x: int) -> str:
        s_x = str(x)
        
        if n[0] != '-':
            for i in range(len(n)):
                if s_x > n[i]:
                    return n[:i] + s_x + n[i:]
            return n + s_x
        else:
            for i in range(1, len(n)):
                if s_x < n[i]:
                    return n[:i] + s_x + n[i:]
            return n + s_x