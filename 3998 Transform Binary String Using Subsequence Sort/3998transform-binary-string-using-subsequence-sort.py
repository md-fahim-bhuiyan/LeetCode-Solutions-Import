class Solution:
    def transformStr(self, s: str, strs: List[str]) -> List[bool]:
        n = len(s)
        z = s.count('1')
        a = []
        for x in strs:
            y = x.count('1')
            b = x.count('?')
            if y > z or y + b < z:
                a.append(False)
                continue
            b = z - y
            c = list(x)
            for i in range(n - 1, -1, -1):
                if c[i] == '?':
                    if b > 0:
                        c[i] = '1'
                        b -= 1
                    else:
                        c[i] = '0'
            y = 0
            z1 = 0
            ok = True
            for i in range(n):
                if s[i] == '1':
                    y += 1
                if c[i] == '1':
                    z1 += 1

                if z1 > y:
                    ok = False
                    break
            a.append(ok)
        return a