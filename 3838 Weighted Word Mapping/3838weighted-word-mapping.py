class Solution:
    def mapWordWeights(self, words: List[str], weights: List[int]) -> str:
        res = []
        for w in words:
            s = sum(weights[ord(c) - 97] for c in w)
            res.append(chr(122 - (s % 26)))
        return "".join(res)