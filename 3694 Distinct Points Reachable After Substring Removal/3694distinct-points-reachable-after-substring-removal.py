class Solution:
    def distinctPoints(self, s: str, k: int) -> int:
        n = len(s)
        cnt = [0, 0]
        for c in s:
            if c == "U":
                cnt[1] += 1
            elif c == "D":
                cnt[1] -= 1
            elif c == "L":
                cnt[0] -= 1
            else:
                cnt[0] += 1
        for i in range(k - 1):
            c = s[i]
            if c == "U":
                cnt[1] -= 1
            elif c == "D":
                cnt[1] += 1
            elif c == "L":
                cnt[0] += 1
            else:
                cnt[0] -= 1
        t = set()
        for i in range(k - 1, n):
            c = s[i]
            if c == "U":
                cnt[1] -= 1
            elif c == "D":
                cnt[1] += 1
            elif c == "L":
                cnt[0] += 1
            else:
                cnt[0] -= 1
            t.add(tuple(cnt))
            c = s[i - k + 1]
            if c == "U":
                cnt[1] += 1
            elif c == "D":
                cnt[1] -= 1
            elif c == "L":
                cnt[0] -= 1
            else:
                cnt[0] += 1
        return len(t)