class Solution:
    def maxSum(self, root: Optional[TreeNode]) -> int:
        if root is None:
            return 0

        # try all start nodes
        start_nodes = []
        queue = deque([(root, None)])
        # collect start nodes and set parent pointers
        while queue:
            front = queue.popleft()
            start = front[0]
            start_parent = front[1]
            start.parent = start_parent
            start_nodes.append(start)
            if start.left:
                queue.append((start.left, start))

            if start.right:
                queue.append((start.right, start))

        # use DFS to find the current sum from start node
        def dfs(node, curr_sum):
            nonlocal local_max
            # find sum starting from node
            # possible next candidates are left child, right child, parent
            local_max = max(local_max, curr_sum)

            if node.parent and node.parent.val not in seen:
                seen.add(node.parent.val)
                dfs(node.parent, curr_sum + node.parent.val)
                seen.remove(node.parent.val)
            
            if node.left and node.left.val not in seen:
                seen.add(node.left.val)
                dfs(node.left, curr_sum + node.left.val)
                seen.remove(node.left.val)

            if node.right and node.right.val not in seen:
                seen.add(node.right.val)
                dfs(node.right, curr_sum + node.right.val)
                seen.remove(node.right.val)
        max_sum = float("-inf")
        for start in start_nodes:
            seen = {start.val}
            local_max = start.val
            dfs(start, start.val)
            max_sum = max(max_sum, local_max)
        return max_sum