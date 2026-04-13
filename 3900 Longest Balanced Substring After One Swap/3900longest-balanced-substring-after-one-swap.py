class Solution:
    def longestBalanced(self, s: str) -> int:
        n = len(s)
        total0 = s.count('0')
        total1 = n - total0

        off = n + 2
        size = 2 * n + 5
        INF = 10**9

        first = [INF] * size
        after0 = [INF] * size
        after1 = [INF] * size

        pref = 0
        zc = 0
        oc = 0

        first[off] = 0

        ans = 0

        for i, ch in enumerate(s, 1):
            if ch == '1':
                pref += 1
                oc += 1
            else:
                pref -= 1
                zc += 1

            cur = pref + off

            if first[cur] == INF:
                first[cur] = i
            if zc > 0 and after0[cur] == INF:
                after0[cur] = i
            if oc > 0 and after1[cur] == INF:
                after1[cur] = i

            p = first[cur]
            if p != INF:
                ans = max(ans, i - p)

            need = pref - 2 + off
            if 0 <= need < size:
                p = first[need] if zc < total0 else after0[need]
                if p != INF:
                    ans = max(ans, i - p)

            need = pref + 2 + off
            if 0 <= need < size:
                p = first[need] if oc < total1 else after1[need]
                if p != INF:
                    ans = max(ans, i - p)

        return ans