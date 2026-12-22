import random

class Solution:
    def __init__(self, n_rows: int, n_cols: int):
        self.rows = n_rows
        self.cols = n_cols
        self.total = n_rows * n_cols
        self.used = set()

    def flip(self) -> [int]:
        if len(self.used) == self.total:
            return []
        
        index = random.randrange(self.total)
        while index in self.used:
            index = (index + 1) % self.total
        
        self.used.add(index)
        return [index // self.cols, index % self.cols]

    def reset(self) -> None:
        self.used.clear()
