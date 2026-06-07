class Solution(object):
    def isAdjacentDiffAtMostTwo(self, s):
        return all(abs(int(a) - int(b)) <= 2 for a, b in zip(s, s[1:]))