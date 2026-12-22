from math import gcd

class Solution:
    def mirrorReflection(self, p: int, q: int) -> int:
        g = gcd(p, q)
        p //= g
        q //= g

        if p % 2 == 1 and q % 2 == 1:
            return 1
        if p % 2 == 1 and q % 2 == 0:
            return 0
        return 2