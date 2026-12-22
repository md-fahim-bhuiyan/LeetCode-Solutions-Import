from collections import deque

class Solution:
    def isCousins(self, root, x, y):
        if root is None:
            return False

        queue = deque([root])

        while queue:
            isFindX = False
            isFindY = False
            for _ in range(len(queue)):
                root = queue.popleft()
                if root.val == x:
                    isFindX = True
                elif root.val == y:
                    isFindY = True
                if root.left and root.right:
                    if (root.left.val == x and root.right.val == y) or (root.left.val == y and root.right.val == x):
                        return False
                if root.left:
                    queue.append(root.left)
                if root.right:
                    queue.append(root.right)
            if isFindX and isFindY:
                return True
            elif isFindX or isFindY:
                return False

        return False