class Solution:
    def score(self, c: List[str], x: str) -> int:
        a, b, xx = Counter(), Counter(), 0
        s0, s1, n0, n1 = [], [], 0, 0
        mr0 = mr1 = 0

        for s in c:
            if s[0] == x and s[1] == x:
                xx += 1
            elif s[0] == x and s[1] != x:
                a[s[1]] += 1
            elif s[1] == x and s[0] != x:
                b[s[0]] += 1

        s0, s1 = list(a.values()), list(b.values())
        n0, n1 = sum(s0), sum(s1)
        if n0 + n1 + xx == 0:
            return 0

        mr0, mr1 = min(n0, xx), min(n1, xx)

        def f(g, m):
            if not g:
                return [0] * (m + 1)
            g = sorted(g, reverse=True)
            sm, cur, res = sum(g), g[:], [0] * (m + 1)
            mx = cur[0]
            res[0] = min(sm // 2, sm - mx)
            for t in range(1, m + 1):
                idx, mx = 0, cur[0]
                for i in range(1, len(cur)):
                    if cur[i] > mx:
                        mx, idx = cur[i], i
                if mx == 0:
                    sm -= 1
                    res[t] = 0
                    continue
                cur[idx] -= 1
                sm -= 1
                mx = cur[0]
                for v in cur:
                    if v > mx:
                        mx = v
                res[t] = 0 if sm <= 0 else min(sm // 2, sm - mx)
            return res

        arr0, arr1 = f(sorted(s0, reverse=True), mr0), f(sorted(s1, reverse=True), mr1)

        best1, pref = -sys.maxsize, []
        for t in range(0, mr1 + 1):
            v = t + arr1[t]
            if v > best1:
                best1 = v
            pref.append(best1)

        ans = 0
        for t0 in range(0, mr0 + 1):
            rem = xx - t0
            k = rem if rem <= mr1 else mr1
            best = pref[k] if k >= 0 else 0
            tot = t0 + arr0[t0] + best
            if tot > ans:
                ans = tot
        return ans