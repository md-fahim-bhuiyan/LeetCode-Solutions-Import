class Solution:
    def nearestPalindromic(self, n: str) -> str:
        num = int(n)
        length = len(n)

        candidates = set([
            10 ** length + 1,
            10 ** (length - 1) - 1
        ])

        prefix = int(n[:(length + 1) // 2])

        for i in (-1, 0, 1):
            new_prefix = str(prefix + i)
            if length % 2 == 0:
                pal = int(new_prefix + new_prefix[::-1])
            else:
                pal = int(new_prefix + new_prefix[:-1][::-1])
            candidates.add(pal)

        candidates.discard(num)

        return str(min(candidates, key=lambda x: (abs(x - num), x)))
