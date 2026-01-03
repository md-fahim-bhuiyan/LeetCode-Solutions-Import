class Solution:
    def validateBinaryTreeNodes(self, n, leftChild, rightChild):
        indegree = [0] * n

        for i in range(n):
            for child in (leftChild[i], rightChild[i]):
                if child != -1:
                    indegree[child] += 1
                    if indegree[child] > 1:
                        return False

        roots = [i for i in range(n) if indegree[i] == 0]
        if len(roots) != 1:
            return False

        root = roots[0]
        visited = set()

        def dfs(node):
            if node in visited:
                return False
            visited.add(node)

            for child in (leftChild[node], rightChild[node]):
                if child != -1:
                    if not dfs(child):
                        return False
            return True

        if not dfs(root):
            return False

        return len(visited) == n
