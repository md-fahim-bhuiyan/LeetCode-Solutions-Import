class Solution:
    def maximumWidth(self, qq):
        cc = {}
        for v in qq:
            if v not in cc:
                cc[v] = 0
            cc[v] += 1
        uu = list(cc.keys())
        nn = len(uu)
        dd = {}
        for i in range(nn):
            x = uu[i]
            if x * 2 not in dd:
                dd[x * 2] = 0
            dd[x * 2] += cc[x] // 2
            for j in range(i + 1, nn):
                y = uu[j]
                s = x + y
                m = cc[x]
                if cc[y] < m:
                    m = cc[y]
                if s not in dd:
                    dd[s] = 0
                dd[s] += m
        ans = 0
        ks = set(list(cc.keys()) + list(dd.keys()))
        for k in ks:
            t = 0
            if k in cc:
                t += cc[k]
            if k in dd:
                t += dd[k]
            if t > ans:
                ans = t 
        return ans