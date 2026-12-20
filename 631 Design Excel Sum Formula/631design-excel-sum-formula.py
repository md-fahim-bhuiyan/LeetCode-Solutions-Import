from collections import defaultdict


class Excel:

    def __init__(self, height: int, width: str):
        self.height = height
        self.width = ord(width) - ord("A") + 1
        self.mat = [[0] * self.width for _ in range(self.height)]
        # Maps (r, c) -> dict of {(dep_r, dep_c): count}
        self.formulas = {}

    def _parse_cell(self, s: str) -> tuple[int, int]:
        c = ord(s[0]) - ord("A")
        r = int(s[1:]) - 1
        return r, c

    def set(self, row: int, column: str, val: int) -> None:
        r, c = row - 1, ord(column) - ord("A")
        self.mat[r][c] = val
        # Overwrite any existing sum formula at this cell
        self.formulas.pop((r, c), None)

    def _eval(self, r: int, c: int, memo: dict) -> int:
        if (r, c) not in self.formulas:
            return self.mat[r][c]
        if (r, c) in memo:
            return memo[(r, c)]

        total = 0
        for (dr, dc), count in self.formulas[(r, c)].items():
            total += self._eval(dr, dc, memo) * count
        memo[(r, c)] = total
        return total

    def get(self, row: int, column: str) -> int:
        r, c = row - 1, ord(column) - ord("A")
        return self._eval(r, c, {})

    def sum(self, row: int, column: str, numbers: list[str]) -> int:
        r, c = row - 1, ord(column) - ord("A")
        counts = defaultdict(int)

        for item in numbers:
            if ":" in item:
                start_str, end_str = item.split(":")
                r1, c1 = self._parse_cell(start_str)
                r2, c2 = self._parse_cell(end_str)
                for rr in range(r1, r2 + 1):
                    for cc in range(c1, c2 + 1):
                        counts[(rr, cc)] += 1
            else:
                rr, cc = self._parse_cell(item)
                counts[(rr, cc)] += 1

        self.formulas[(r, c)] = counts
        return self.get(row, column)


# Your Excel object will be instantiated and called as such:
# obj = Excel(height, width)
# obj.set(row,column,val)
# param_2 = obj.get(row,column)
# param_3 = obj.sum(row,column,numbers)
