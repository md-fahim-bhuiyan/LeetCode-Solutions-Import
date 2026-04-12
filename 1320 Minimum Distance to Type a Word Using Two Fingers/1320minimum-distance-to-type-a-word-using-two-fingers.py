class Solution:
    def minimumDistance(self, word: str) -> int:
        from functools import lru_cache

        def pos(c):
            idx = ord(c) - ord('A')
            return idx // 6, idx % 6

        def dist(a, b):
            if a is None or b is None:
                return 0
            x1, y1 = pos(a)
            x2, y2 = pos(b)
            return abs(x1 - x2) + abs(y1 - y2)

        @lru_cache(None)
        def dp(i, f1, f2):
            if i == len(word):
                return 0

            cur = word[i]

            # Option 1: Move finger 1
            move_f1 = dist(f1, cur) + dp(i + 1, cur, f2)

            # Option 2: Move finger 2
            move_f2 = dist(f2, cur) + dp(i + 1, f1, cur)

            return min(move_f1, move_f2)

        return dp(0, None, None)
