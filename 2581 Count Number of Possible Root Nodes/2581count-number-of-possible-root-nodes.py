from collections import defaultdict

class Solution:
    def rootCount(self, edges: list[list[int]], guesses: list[list[int]], k: int) -> int:
        adj = defaultdict(list)
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)
        
        # Store guesses in a set for O(1) lookup
        guess_set = {(u, v) for u, v in guesses}
        
        # Step 1: DFS from root 0 to get initial count
        self.current_score = 0
        def get_initial_score(u, p):
            for v in adj[u]:
                if v != p:
                    if (u, v) in guess_set:
                        self.current_score += 1
                    get_initial_score(v, u)
        
        get_initial_score(0, -1)
        
        # Step 2: Rerooting DFS
        self.valid_roots = 0
        def reroot(u, p, score):
            if score >= k:
                self.valid_roots += 1
            
            for v in adj[u]:
                if v != p:
                    # Move root from u to v
                    next_score = score
                    # u was parent of v, now v is parent of u
                    if (u, v) in guess_set: next_score -= 1
                    if (v, u) in guess_set: next_score += 1
                    reroot(v, u, next_score)
        
        reroot(0, -1, self.current_score)
        return self.valid_roots