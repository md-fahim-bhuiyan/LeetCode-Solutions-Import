class Solution:
    def largestPrime(self, n: int) -> int:
        if n < 2:
            return 0
            
        p = [True] * (n + 1)
        p[0] = p[1] = False
        
        for i in range(2, int(n**0.5) + 1):
            if p[i]:
                for j in range(i * i, n + 1, i):
                    p[j] = False
        
        ans = 0
        s = 0
        for i in range(2, n + 1):
            if p[i]:
                s += i
                if s > n:
                    break
                if p[s]:
                    ans = s
                    
        return ans