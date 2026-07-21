from collections import Counter

class Solution:
    def nextBeautifulNumber(self, n: int) -> int:
        def isBalanced(x):
            cnt = Counter(str(x))
            for digit, freq in cnt.items():
                if freq != int(digit):
                    return False
            return True

        x = n + 1
        while True:
            if isBalanced(x):
                return x
            x += 1