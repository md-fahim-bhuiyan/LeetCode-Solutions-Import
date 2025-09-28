class Solution:
    def decimalRepresentation(self, n: int) -> List[int]:
            return [int(d) * 10**i for i, d in enumerate(str(n)[::-1]) if d != '0'][::-1]
