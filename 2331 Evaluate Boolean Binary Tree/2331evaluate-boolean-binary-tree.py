class Solution:
    def evaluateTree(self, root):
        # Leaf node
        if not root.left and not root.right:
            return root.val == 1
        
        left = self.evaluateTree(root.left)
        right = self.evaluateTree(root.right)
        
        if root.val == 2:      # OR
            return left or right
        else:                  # AND (root.val == 3)
            return left and right
