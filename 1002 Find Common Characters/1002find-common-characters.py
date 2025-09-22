import functools, collections

class Solution:
    def commonChars(self, words: list[str]) -> list[str]:
        common = functools.reduce(lambda a, b: a & b, map(collections.Counter, words))
        return list(common.elements())
