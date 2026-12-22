from collections import defaultdict
import sys
sys.setrecursionlimit(10**7)

class Solution:
    def loudAndRich(self, richer, quiet):
        n = len(quiet)
        graph = defaultdict(list)

        # build edges: a → b means a richer than b
        for a, b in richer:
            graph[b].append(a)

        ans = [-1] * n

        def dfs(x):
            if ans[x] != -1:
                return ans[x]

            # start assuming x is the quietest among those >= x
            best = x  

            # check all richer people
            for r in graph[x]:
                cand = dfs(r)
                if quiet[cand] < quiet[best]:
                    best = cand

            ans[x] = best
            return best

        for i in range(n):
            dfs(i)

        return ans
