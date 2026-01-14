from collections import deque

class Solution:
    def isEvenOddTree(self, root: Optional[TreeNode]) -> bool:
        queue = deque([root])
        level = 0
        
        while queue:
            prev_val = None
            level_size = len(queue)
            
            for _ in range(level_size):
                node = queue.popleft()
                val = node.val
                
                if level % 2 == 0:
                    if val % 2 == 0 or (prev_val is not None and val <= prev_val):
                        return False
                else:
                    if val % 2 != 0 or (prev_val is not None and val >= prev_val):
                        return False
                
                prev_val = val
                
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
            
            level += 1
            
        return True