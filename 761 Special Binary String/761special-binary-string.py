class Solution:
    def makeLargestSpecial(self, s: str) -> str:
        if len(s) <= 2:
            return s

        parts = []
        count = 0
        start = 0

        for i, ch in enumerate(s):
            if ch == '1':
                count += 1
            else:
                count -= 1

            if count == 0:
                parts.append('1' + self.makeLargestSpecial(s[start + 1:i]) + '0')
                start = i + 1

        parts.sort(reverse=True)
        return ''.join(parts)