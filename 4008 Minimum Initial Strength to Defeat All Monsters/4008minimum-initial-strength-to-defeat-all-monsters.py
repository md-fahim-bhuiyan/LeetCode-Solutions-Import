class Solution:
    def minInitialStrength(self, monsters: list[int], boosts: list[list[int]]) -> int:
        lz = len(monsters)
        qw = [0] * (lz + 1)
        for f in boosts:
            v1 = f[0]
            v2 = f[1]
            v3 = f[2]
            qw[v1] = qw[v1] + v3
            qw[v2 + 1] = qw[v2 + 1] - v3
        cx = 0
        for k in range(lz):
            cx = cx + qw[k]
            qw[k] = cx
        p = 0
        idx = lz - 1
        
        while idx > -1:
            m1 = monsters[idx]
            b1 = qw[idx]
            r = 0
            if p > 0:
                r = p + m1
                
            w = m1 - b1
            if w > r:
                r = w
            p = r
            idx = idx - 1
        return p