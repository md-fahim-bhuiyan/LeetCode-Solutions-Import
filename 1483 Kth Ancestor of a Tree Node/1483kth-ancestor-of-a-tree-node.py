class TreeAncestor:
    def __init__(self, n, parent):
        LOG = 17
        self.up = [[-1] * n for _ in range(LOG)]
        self.up[0] = parent
        for i in range(1, LOG):
            for v in range(n):
                p = self.up[i - 1][v]
                self.up[i][v] = -1 if p == -1 else self.up[i - 1][p]

    def getKthAncestor(self, node, k):
        i = 0
        while node != -1 and k:
            if k & 1:
                node = self.up[i][node]
            k >>= 1
            i += 1
        return node
