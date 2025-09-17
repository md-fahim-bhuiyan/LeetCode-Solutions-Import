from collections import deque

class Solution:
    def robotWithString(self, s: str) -> str:
        n = len(s)
        s = deque(s)
        t = []
        p = []

        # Precompute the smallest remaining char in s for fast comparison
        min_s = [None]*n
        min_char = chr(255)
        for i in range(n-1, -1, -1):
            min_char = min(min_char, s[i])
            min_s[i] = min_char

        idx = 0
        while s or t:
            # Move from s to t
            while s and (not t or t[-1] > min_s[idx]):
                t.append(s.popleft())
                idx += 1

            # Pop from t to paper
            if t:
                p.append(t.pop())

        return ''.join(p)
