from typing import List

class Solution:
    def numberWays(self, hats: List[List[int]]) -> int:
        kMod = 1_000_000_007
        nHats = 40
        nPeople = len(hats)
        nAssignments = 1 << nPeople
        hatToPeople = [[] for _ in range(nHats + 1)]
        dp = [0] * nAssignments
        dp[0] = 1

        for i in range(nPeople):
            for hat in hats[i]:
                hatToPeople[hat].append(i)

        for h in range(1, nHats + 1):
            for j in range(nAssignments - 1, -1, -1):
                for p in hatToPeople[h]:
                    if (j >> p) & 1:
                        dp[j] += dp[j ^ (1 << p)]
                        dp[j] %= kMod

        return dp[nAssignments - 1]