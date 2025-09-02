from itertools import combinations

class CombinationIterator:

    def __init__(self, characters: str, combinationLength: int):
        # Precompute all combinations in lexicographical order
        self.combos = [''.join(c) for c in combinations(characters, combinationLength)]
        self.index = 0  # Pointer to next combination

    def next(self) -> str:
        combo = self.combos[self.index]
        self.index += 1
        return combo

    def hasNext(self) -> bool:
        return self.index < len(self.combos)
