#copy paste

from typing import List
from collections import defaultdict

class Solution:
    def countSubTrees(self, n: int, edges: List[List[int]], labels: str) -> List[int]:
        ans = [0] * n
        tree = defaultdict(list)

        for u, v in edges:
            tree[u].append(v)
            tree[v].append(u)

        def dfs(u: int, parent: int) -> List[int]:
            count = [0] * 26  # counts of each letter in this subtree

            for v in tree[u]:
                if v == parent:
                    continue
                child_count = dfs(v, u)
                for i in range(26):
                    count[i] += child_count[i]

            count[ord(labels[u]) - ord('a')] += 1
            ans[u] = count[ord(labels[u]) - ord('a')]
            return count

        dfs(0, -1)
        return ans
