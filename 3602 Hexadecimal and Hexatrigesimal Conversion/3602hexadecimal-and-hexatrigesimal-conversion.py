a16 = [str(x) for x in range(10)] + [chr(x+65) for x in range(6)]
a36 = [str(x) for x in range(10)] + [chr(x+65) for x in range(26)]
class Solution:
    def concatHex36(self, n: int) -> str:
        x = n**2
        res = []
        while x:
            x, d = divmod(x, 16)
            res.append(a16[d])
        s1 = ''.join(reversed(res))
        x = n**3
        res = []
        while x:
            x, d = divmod(x, 36)
            res.append(a36[d])
        s2 = ''.join(reversed(res))
        return s1 + s2