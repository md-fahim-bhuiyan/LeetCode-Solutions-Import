from collections import defaultdict, deque

class Solution:
    def distanceK(self, root, target, k):
        graph = defaultdict(list)

        # Build undirected graph
        def build(node):
            if not node:
                return
            if node.left:
                graph[node.val].append(node.left.val)
                graph[node.left.val].append(node.val)
                build(node.left)
            if node.right:
                graph[node.val].append(node.right.val)
                graph[node.right.val].append(node.val)
                build(node.right)

        build(root)

        # BFS from target
        q = deque([(target.val, 0)])
        visited = {target.val}
        result = []

        while q:
            node, dist = q.popleft()

            if dist == k:
                result.append(node)
                continue

            for nxt in graph[node]:
                if nxt not in visited:
                    visited.add(nxt)
                    q.append((nxt, dist + 1))

        return result
