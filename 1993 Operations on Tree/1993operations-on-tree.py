class LockingTree:
    def __init__(self, parent):
        self.parent = parent
        self.n = len(parent)
        self.locked = [None] * self.n  # None means unlocked
        self.children = [[] for _ in range(self.n)]
        
        for i in range(1, self.n):
            self.children[parent[i]].append(i)

    def lock(self, num, user):
        if self.locked[num] is not None:
            return False
        self.locked[num] = user
        return True

    def unlock(self, num, user):
        if self.locked[num] != user:
            return False
        self.locked[num] = None
        return True

    def upgrade(self, num, user):
        if self.locked[num] is not None:
            return False  # Node must be unlocked
        
        # Check for locked ancestors
        p = self.parent[num]
        while p != -1:
            if self.locked[p] is not None:
                return False
            p = self.parent[p]

        # Check for locked descendants
        locked_descendants = []

        def dfs(node):
            if self.locked[node] is not None:
                locked_descendants.append(node)
            for child in self.children[node]:
                dfs(child)
                
        dfs(num)
        
        if not locked_descendants:
            return False  # No locked descendants

        # Unlock all descendants
        for node in locked_descendants:
            self.locked[node] = None
        
        # Lock this node
        self.locked[num] = user
        return True
