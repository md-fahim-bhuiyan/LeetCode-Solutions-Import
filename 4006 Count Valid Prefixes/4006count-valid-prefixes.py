class Solution:
    def countValidPrefixes(self, s: str) -> int:
        z1 = 0
        x2 = 0
        pp = 0
        for cc in s:
            if cc == '0':
                z1 = z1 + 1
            else:
                x2 = x2 + 1
            df = z1 - x2
            if df < 0:
                df = df * -1 
            if df <= 1:
                pp = pp + 1
        return pp