class Solution:
    def buildTree(self, inorder: List[int], postorder: List[int]) -> Optional[TreeNode]:
        inorder_index = {val: i for i, val in enumerate(inorder)}
        self.post_idx = len(postorder) - 1
        
        def array_to_tree(left, right):
            if left > right:
                return None
            
            root_val = postorder[self.post_idx]
            self.post_idx -= 1
            root = TreeNode(root_val)
            
            idx = inorder_index[root_val]
            root.right = array_to_tree(idx + 1, right)
            root.left = array_to_tree(left, idx - 1)
            return root
        
        return array_to_tree(0, len(inorder) - 1)
