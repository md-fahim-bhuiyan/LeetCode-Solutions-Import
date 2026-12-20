class Solution:
    def findMismatchedSegments(self, s1: str, s2: str) -> list[list[str]]:
        res = []
        start = -1
        for i, (a, b) in enumerate(zip(s1, s2)):
            if a != b:
                if start < 0:
                    start = i
            elif start >= 0:
                res.append([s1[start:i], s2[start:i]])
                start = -1
        if start >= 0:
            res.append([s1[start:], s2[start:]])
        return res