class Solution(object):
    def maxCoins(self, piles):
        piles = list(sorted(piles))
        n = len(piles)//3
        return sum(piles[n:3*n:2])