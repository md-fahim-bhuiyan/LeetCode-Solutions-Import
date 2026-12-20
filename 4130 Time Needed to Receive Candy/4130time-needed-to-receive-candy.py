class Solution:
    def candyDistribution(self, numAdults: int, numChildren: int) -> int:
        a = numAdults
        c = numChildren + 1
        t = 0

        while True:
            ag = a if a < 4 else 4
            cg = 12- ag
            if c <= cg:
                return t
            a -= ag
            c -= cg
            t += 5