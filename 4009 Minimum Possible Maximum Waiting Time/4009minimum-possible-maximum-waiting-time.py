class Solution:
    def minMaxWaitingTime(self, qq, ff):
        dd = {(0, 0, 0): 0}
        tt = 0
        ss = 0
        for vv in qq:
            nn = {}
            for (a, b, c), g in dd.items():
                r1 = tt - c
                x = ff[0] - c
                y = ff[1] - r1
                if x >= vv:
                    na = vv
                    nb = b - a if b > a else 0
                    ng = g if g > a else a
                    k = (na, nb, c + vv)
                    if k not in nn or ng < nn[k]:
                        nn[k] = ng
                if y >= vv:
                    na = a - b if a > b else 0
                    nb = vv
                    ng = g if g > b else b
                    k = (na, nb, c)
                    if k not in nn or ng < nn[k]:
                        nn[k] = ng
            if not nn:
                break 
            dd = nn
            tt += vv
            ss += 1
        if ss == 0:
            return -1
        return min(dd.values())