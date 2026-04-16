class Solution:
    def countPalindromePaths(self, parent, s):
        from collections import defaultdict
        
        n = len(parent)
        tree = [[] for _ in range(n)]
        
        for i in range(1, n):
            tree[parent[i]].append(i)
        
        # Step 1: compute mask for every node
        masks = [0] * n
        
        def dfs(node):
            for child in tree[node]:
                masks[child] = masks[node] ^ (1 << (ord(s[child]) - ord('a')))
                dfs(child)
        
        dfs(0)
        
        # Step 2: count pairs globally
        freq = defaultdict(int)
        res = 0
        
        for mask in masks:
            # same mask (all even)
            res += freq[mask]
            
            # one bit different
            for i in range(26):
                res += freq[mask ^ (1 << i)]
            
            freq[mask] += 1
        
        return res