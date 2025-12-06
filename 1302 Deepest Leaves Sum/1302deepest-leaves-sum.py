from collections import deque

class Solution:
    def deepestLeavesSum(self, root):
        ans = 0
        q = deque([root])

        while q:
            ans = 0
            for _ in range(len(q)):
                node = q.popleft()
                ans += node.val
                if node.left:
                    q.append(node.left)
                if node.right:
                    q.append(node.right)

        return ans
