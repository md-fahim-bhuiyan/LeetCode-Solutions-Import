class Solution:
    def decryptMessage(self, s: str) -> str:
        res = []
        for tok in s.split():
            w, k = tok.split('#')
            sh = int(k) % 26
            dw = ''.join(chr((ord(c) - 97 - sh) % 26 + 97) for c in w)
            res.append(dw)
        return ' '.join(res)