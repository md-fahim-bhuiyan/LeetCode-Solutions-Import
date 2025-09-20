class WordFilter:
    def __init__(self, words: list[str]):
        self.keyToIndex = {}
        for i, word in enumerate(words):
            prefixes = [word[:j] for j in range(len(word)+1)]
            suffixes = [word[j:] for j in range(len(word)+1)]
            for pre in prefixes:
                for suf in suffixes:
                    self.keyToIndex[pre + '_' + suf] = i

    def f(self, prefix: str, suffix: str) -> int:
        return self.keyToIndex.get(prefix + '_' + suffix, -1)
