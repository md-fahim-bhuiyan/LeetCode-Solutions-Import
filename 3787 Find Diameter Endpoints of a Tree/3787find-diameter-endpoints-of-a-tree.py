class Solution:
    def treeit(self, edges):
        g = defaultdict(set)
        for a,b in edges:g[a].add(b);g[b].add(a);
        return g        

    def findSpecialNodes(self, n: int, edges: List[List[int]]) -> str:
        g = self.treeit(edges)
        length = cache(lambda node, p = None: max((1 + length(to, node) for to in g[node] if to != p), default=1))
        roots_len = [length(i) for i in range(n)]        
        perimeter = max(roots_len)
        return ''.join(roots_len[i] == perimeter and '1' or '0' for i in range(n))