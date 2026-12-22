import random

class Solution:
    def __init__(self, n: int, blacklist: list[int]):
        self.mapping = {}
        self.bound = n - len(blacklist)  # size of valid range
        
        black = set(blacklist)
        # remap black numbers in [0, bound-1] to valid numbers >= bound
        last = n - 1
        for b in blacklist:
            if b < self.bound:
                # find next available number from the end
                while last in black:
                    last -= 1
                self.mapping[b] = last
                last -= 1

    def pick(self) -> int:
        # pick random number in [0, bound-1]
        r = random.randint(0, self.bound - 1)
        # remap if in mapping
        return self.mapping.get(r, r)
