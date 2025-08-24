from collections import Counter

class Solution:
    def getHint(self, secret: str, guess: str) -> str:
        bulls = 0
        s_remain = []
        g_remain = []

        for s, g in zip(secret, guess):
            if s == g:
                bulls += 1
            else:
                s_remain.append(s)
                g_remain.append(g)

        secret_count = Counter(s_remain)
        guess_count = Counter(g_remain)

        cows = 0
        for d in guess_count:
            if d in secret_count:
                cows += min(secret_count[d], guess_count[d])

        return f"{bulls}A{cows}B"
