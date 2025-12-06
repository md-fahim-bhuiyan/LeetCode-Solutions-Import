class Solution:
    def distinctEchoSubstrings(self, text: str) -> int:
        n = len(text)
        base = 131
        mod1 = 10**9 + 7
        mod2 = 10**9 + 9

        h1 = [0] * (n + 1)
        h2 = [0] * (n + 1)
        p1 = [1] * (n + 1)
        p2 = [1] * (n + 1)

        for i, ch in enumerate(text):
            x = ord(ch)
            h1[i+1] = (h1[i] * base + x) % mod1
            h2[i+1] = (h2[i] * base + x) % mod2
            p1[i+1] = (p1[i] * base) % mod1
            p2[i+1] = (p2[i] * base) % mod2

        def get_hash(l, r):
            a1 = (h1[r] - h1[l] * p1[r - l]) % mod1
            a2 = (h2[r] - h2[l] * p2[r - l]) % mod2
            return (a1, a2)

        seen = set()

        for length in range(2, n+1, 2):
            half = length // 2
            for i in range(n - length + 1):
                mid = i + half
                if get_hash(i, mid) == get_hash(mid, i + length):
                    # store hash of the whole substring content
                    seen.add(get_hash(i, i + length))

        return len(seen)
