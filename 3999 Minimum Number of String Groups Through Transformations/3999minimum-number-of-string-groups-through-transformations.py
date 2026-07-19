class Solution:
    def minimumGroups(self, words: List[str]) -> int:
        def f(x):
            if not x:
                return ""
            y = x + x
            n = len(x)
            a = 0
            b = 1
            c = 0
            while a < n and b < n and c < n:
                if y[a + c] == y[b + c]:
                    c += 1
                elif y[a + c] > y[b + c]:
                    a = a + c + 1
                    if a == b:
                        a += 1
                    c = 0
                else:
                    b = b + c + 1
                    if a == b:
                        b += 1
                    c = 0
            z = min(a, b)
            return y[z:z + n]
        a = set()
        for x in words:
            y = x[::2]
            z = x[1::2]
            b = f(y)
            c = f(z)
            a.add((b, c))
        return len(a)