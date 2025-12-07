class Solution:
    def completePrime(self, num: int) -> bool:
        def isPrime(n):
            if n < 2:
                return False
            if n in (2, 3):
                return True
            if n % 2 == 0 or n % 3 == 0:
                return False
            
            i = 5
            while i * i <= n:
                if n % i == 0 or n % (i + 2) == 0:
                    return False
                i += 6
            return True
        
        s = str(num)
        n = len(s)

        for i in range(1, n + 1):
            if not isPrime(int(s[:i])):
                return False
        
        # Check all suffixes
        for i in range(n):
            if not isPrime(int(s[i:])):
                return False
        
        return True